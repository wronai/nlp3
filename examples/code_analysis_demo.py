#!/usr/bin/env python3
"""Code Analysis Demo Script - 30 Use Cases"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from nlp3.adapters.code_use_cases import run_code_analysis_demo


def main():
    """Run code analysis demo"""
    if len(sys.argv) > 1:
        root_path = sys.argv[1]
    else:
        root_path = "."
    
    print(f"🔍 Analyzing code in: {Path(root_path).absolute()}")
    print("=" * 60)
    
    try:
        results = run_code_analysis_demo(root_path)
        
        print("\n" + "=" * 60)
        print("✅ Demo completed successfully!")
        print(f"📊 Analyzed {len(results)} use cases")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
