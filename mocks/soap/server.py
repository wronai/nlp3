#!/usr/bin/env python3
"""
Simple SOAP/XML Mock Server for testing
"""

from flask import Flask, request, Response
from datetime import datetime

app = Flask(__name__)

# =============================================================================
# Mock Data
# =============================================================================

USERS = {
    "1": {"id": "1", "name": "Jan Kowalski", "email": "jan@example.com"},
    "2": {"id": "2", "name": "Anna Nowak", "email": "anna@example.com"},
}

# =============================================================================
# WSDL Definition
# =============================================================================

WSDL = """<?xml version="1.0" encoding="UTF-8"?>
<definitions xmlns="http://schemas.xmlsoap.org/wsdl/"
             xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
             xmlns:tns="http://example.com/userservice"
             xmlns:xsd="http://www.w3.org/2001/XMLSchema"
             name="UserService"
             targetNamespace="http://example.com/userservice">

  <types>
    <xsd:schema targetNamespace="http://example.com/userservice">
      <xsd:element name="GetUserRequest">
        <xsd:complexType>
          <xsd:sequence>
            <xsd:element name="userId" type="xsd:string"/>
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
      <xsd:element name="GetUserResponse">
        <xsd:complexType>
          <xsd:sequence>
            <xsd:element name="id" type="xsd:string"/>
            <xsd:element name="name" type="xsd:string"/>
            <xsd:element name="email" type="xsd:string"/>
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
      <xsd:element name="ListUsersResponse">
        <xsd:complexType>
          <xsd:sequence>
            <xsd:element name="user" type="tns:UserType" maxOccurs="unbounded"/>
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
      <xsd:complexType name="UserType">
        <xsd:sequence>
          <xsd:element name="id" type="xsd:string"/>
          <xsd:element name="name" type="xsd:string"/>
          <xsd:element name="email" type="xsd:string"/>
        </xsd:sequence>
      </xsd:complexType>
    </xsd:schema>
  </types>

  <message name="GetUserInput">
    <part name="parameters" element="tns:GetUserRequest"/>
  </message>
  <message name="GetUserOutput">
    <part name="parameters" element="tns:GetUserResponse"/>
  </message>
  <message name="ListUsersInput"/>
  <message name="ListUsersOutput">
    <part name="parameters" element="tns:ListUsersResponse"/>
  </message>

  <portType name="UserServicePortType">
    <operation name="GetUser">
      <input message="tns:GetUserInput"/>
      <output message="tns:GetUserOutput"/>
    </operation>
    <operation name="ListUsers">
      <input message="tns:ListUsersInput"/>
      <output message="tns:ListUsersOutput"/>
    </operation>
  </portType>

  <binding name="UserServiceBinding" type="tns:UserServicePortType">
    <soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/>
    <operation name="GetUser">
      <soap:operation soapAction="http://example.com/userservice/GetUser"/>
      <input><soap:body use="literal"/></input>
      <output><soap:body use="literal"/></output>
    </operation>
    <operation name="ListUsers">
      <soap:operation soapAction="http://example.com/userservice/ListUsers"/>
      <input><soap:body use="literal"/></input>
      <output><soap:body use="literal"/></output>
    </operation>
  </binding>

  <service name="UserService">
    <port name="UserServicePort" binding="tns:UserServiceBinding">
      <soap:address location="http://localhost:8080/soap"/>
    </port>
  </service>
</definitions>
"""

# =============================================================================
# Endpoints
# =============================================================================

@app.route('/health')
def health():
    return {'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}


@app.route('/wsdl')
def wsdl():
    return Response(WSDL, mimetype='application/xml')


@app.route('/soap', methods=['POST'])
def soap_endpoint():
    """Handle SOAP requests"""
    import xml.etree.ElementTree as ET
    
    try:
        body = request.data.decode('utf-8')
        root = ET.fromstring(body)
        
        # Extract namespace
        ns = {
            'soap': 'http://schemas.xmlsoap.org/soap/envelope/',
            'tns': 'http://example.com/userservice'
        }
        
        # Find the operation in SOAP body
        soap_body = root.find('.//soap:Body', ns)
        
        # Check for GetUser request
        get_user = soap_body.find('.//tns:GetUserRequest', ns)
        if get_user is not None:
            user_id = get_user.find('tns:userId', ns)
            if user_id is not None:
                user = USERS.get(user_id.text)
                if user:
                    response = create_get_user_response(user)
                    return Response(response, mimetype='application/xml')
                else:
                    return create_soap_fault("User not found"), 404
        
        # Check for ListUsers request
        list_users = soap_body.find('.//tns:ListUsersRequest', ns)
        if list_users is not None or 'ListUsers' in body:
            response = create_list_users_response()
            return Response(response, mimetype='application/xml')
        
        return create_soap_fault("Unknown operation"), 400
        
    except Exception as e:
        return create_soap_fault(str(e)), 500


def create_get_user_response(user):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
               xmlns:tns="http://example.com/userservice">
  <soap:Body>
    <tns:GetUserResponse>
      <tns:id>{user['id']}</tns:id>
      <tns:name>{user['name']}</tns:name>
      <tns:email>{user['email']}</tns:email>
    </tns:GetUserResponse>
  </soap:Body>
</soap:Envelope>"""


def create_list_users_response():
    users_xml = ""
    for user in USERS.values():
        users_xml += f"""
      <tns:user>
        <tns:id>{user['id']}</tns:id>
        <tns:name>{user['name']}</tns:name>
        <tns:email>{user['email']}</tns:email>
      </tns:user>"""
    
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
               xmlns:tns="http://example.com/userservice">
  <soap:Body>
    <tns:ListUsersResponse>{users_xml}
    </tns:ListUsersResponse>
  </soap:Body>
</soap:Envelope>"""


def create_soap_fault(message):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <soap:Fault>
      <faultcode>soap:Server</faultcode>
      <faultstring>{message}</faultstring>
    </soap:Fault>
  </soap:Body>
</soap:Envelope>"""


if __name__ == '__main__':
    print("🚀 SOAP Mock Server running on port 8080")
    app.run(host='0.0.0.0', port=8080)
