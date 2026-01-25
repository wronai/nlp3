const express = require('express');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 3000;
const DELAY_MS = parseInt(process.env.DELAY_MS || '0');

app.use(cors());
app.use(express.json());

// Simulate delay if configured
const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

// =============================================================================
// Mock Data
// =============================================================================

const users = [
  { id: 1, name: 'Jan Kowalski', email: 'jan@example.com', city: 'Warszawa', active: true },
  { id: 2, name: 'Anna Nowak', email: 'anna@example.com', city: 'Kraków', active: true },
  { id: 3, name: 'Piotr Wiśniewski', email: 'piotr@example.com', city: 'Gdańsk', active: false },
  { id: 4, name: 'Maria Dąbrowska', email: 'maria@example.com', city: 'Warszawa', active: true },
];

const products = [
  { id: 1, name: 'Laptop', price: 3999.99, category: 'electronics', stock: 15 },
  { id: 2, name: 'Smartphone', price: 2499.00, category: 'electronics', stock: 42 },
  { id: 3, name: 'Headphones', price: 299.99, category: 'accessories', stock: 100 },
  { id: 4, name: 'Keyboard', price: 149.00, category: 'accessories', stock: 0 },
];

const orders = [
  { id: 1, userId: 1, productId: 1, quantity: 1, status: 'delivered', createdAt: '2026-01-15T10:30:00Z' },
  { id: 2, userId: 2, productId: 2, quantity: 2, status: 'shipped', createdAt: '2026-01-20T14:45:00Z' },
  { id: 3, userId: 1, productId: 3, quantity: 1, status: 'pending', createdAt: '2026-01-24T09:00:00Z' },
];

// =============================================================================
// Endpoints
// =============================================================================

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', timestamp: new Date().toISOString() });
});

// API info
app.get('/api', (req, res) => {
  res.json({
    name: 'Mock REST API',
    version: '1.0.0',
    endpoints: [
      'GET /api/users',
      'GET /api/users/:id',
      'POST /api/users',
      'PUT /api/users/:id',
      'DELETE /api/users/:id',
      'GET /api/products',
      'GET /api/products/:id',
      'GET /api/orders',
      'POST /api/orders',
    ]
  });
});

// --- Users ---

app.get('/api/users', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  let result = [...users];
  
  // Filter by city
  if (req.query.city) {
    result = result.filter(u => u.city.toLowerCase() === req.query.city.toLowerCase());
  }
  
  // Filter by active status
  if (req.query.active !== undefined) {
    const active = req.query.active === 'true';
    result = result.filter(u => u.active === active);
  }
  
  // Pagination
  const page = parseInt(req.query.page) || 1;
  const limit = parseInt(req.query.limit) || 10;
  const start = (page - 1) * limit;
  const paged = result.slice(start, start + limit);
  
  res.json({
    data: paged,
    meta: {
      total: result.length,
      page,
      limit,
      totalPages: Math.ceil(result.length / limit)
    }
  });
});

app.get('/api/users/:id', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const user = users.find(u => u.id === parseInt(req.params.id));
  if (!user) {
    return res.status(404).json({ error: 'User not found', code: 'USER_NOT_FOUND' });
  }
  res.json(user);
});

app.post('/api/users', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const { name, email, city } = req.body;
  
  if (!name || !email) {
    return res.status(400).json({ 
      error: 'Validation failed', 
      code: 'VALIDATION_ERROR',
      details: {
        name: !name ? 'Name is required' : null,
        email: !email ? 'Email is required' : null,
      }
    });
  }
  
  const newUser = {
    id: users.length + 1,
    name,
    email,
    city: city || 'Unknown',
    active: true
  };
  
  users.push(newUser);
  res.status(201).json(newUser);
});

app.put('/api/users/:id', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const index = users.findIndex(u => u.id === parseInt(req.params.id));
  if (index === -1) {
    return res.status(404).json({ error: 'User not found', code: 'USER_NOT_FOUND' });
  }
  
  users[index] = { ...users[index], ...req.body };
  res.json(users[index]);
});

app.delete('/api/users/:id', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const index = users.findIndex(u => u.id === parseInt(req.params.id));
  if (index === -1) {
    return res.status(404).json({ error: 'User not found', code: 'USER_NOT_FOUND' });
  }
  
  users.splice(index, 1);
  res.status(204).send();
});

// --- Products ---

app.get('/api/products', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  let result = [...products];
  
  // Filter by category
  if (req.query.category) {
    result = result.filter(p => p.category === req.query.category);
  }
  
  // Filter by price range
  if (req.query.minPrice) {
    result = result.filter(p => p.price >= parseFloat(req.query.minPrice));
  }
  if (req.query.maxPrice) {
    result = result.filter(p => p.price <= parseFloat(req.query.maxPrice));
  }
  
  // Filter in stock
  if (req.query.inStock === 'true') {
    result = result.filter(p => p.stock > 0);
  }
  
  res.json({
    data: result,
    meta: { total: result.length }
  });
});

app.get('/api/products/:id', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const product = products.find(p => p.id === parseInt(req.params.id));
  if (!product) {
    return res.status(404).json({ error: 'Product not found', code: 'PRODUCT_NOT_FOUND' });
  }
  res.json(product);
});

// --- Orders ---

app.get('/api/orders', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  let result = [...orders];
  
  // Filter by user
  if (req.query.userId) {
    result = result.filter(o => o.userId === parseInt(req.query.userId));
  }
  
  // Filter by status
  if (req.query.status) {
    result = result.filter(o => o.status === req.query.status);
  }
  
  // Enrich with user and product data
  const enriched = result.map(order => ({
    ...order,
    user: users.find(u => u.id === order.userId),
    product: products.find(p => p.id === order.productId),
  }));
  
  res.json({
    data: enriched,
    meta: { total: enriched.length }
  });
});

app.post('/api/orders', async (req, res) => {
  if (DELAY_MS) await delay(DELAY_MS);
  
  const { userId, productId, quantity } = req.body;
  
  // Validation
  const user = users.find(u => u.id === userId);
  const product = products.find(p => p.id === productId);
  
  if (!user) {
    return res.status(400).json({ error: 'Invalid user', code: 'INVALID_USER' });
  }
  if (!product) {
    return res.status(400).json({ error: 'Invalid product', code: 'INVALID_PRODUCT' });
  }
  if (product.stock < (quantity || 1)) {
    return res.status(400).json({ error: 'Insufficient stock', code: 'INSUFFICIENT_STOCK' });
  }
  
  const newOrder = {
    id: orders.length + 1,
    userId,
    productId,
    quantity: quantity || 1,
    status: 'pending',
    createdAt: new Date().toISOString()
  };
  
  orders.push(newOrder);
  product.stock -= newOrder.quantity;
  
  res.status(201).json({
    ...newOrder,
    user,
    product
  });
});

// --- Error simulation ---

app.get('/api/error/:code', (req, res) => {
  const code = parseInt(req.params.code);
  res.status(code).json({ 
    error: `Simulated ${code} error`, 
    code: `ERROR_${code}` 
  });
});

app.get('/api/timeout', async (req, res) => {
  await delay(60000); // 60 second delay
  res.json({ message: 'This should timeout' });
});

app.get('/api/random-error', (req, res) => {
  if (Math.random() > 0.5) {
    res.status(500).json({ error: 'Random failure', code: 'RANDOM_ERROR' });
  } else {
    res.json({ message: 'Success' });
  }
});

// =============================================================================
// Start Server
// =============================================================================

app.listen(PORT, () => {
  console.log(`🚀 REST Mock API running on port ${PORT}`);
  console.log(`   Delay: ${DELAY_MS}ms`);
});
