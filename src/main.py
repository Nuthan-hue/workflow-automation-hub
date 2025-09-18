"""
Workflow Automation Hub - Main Entry Point
Day 1: Basic trigger detection setup
"""

import os
import sys
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent))

from core.state import WorkflowState
from nodes.triggers.email_trigger import detect_trigger_type

def main():
    """Main application entry point"""
    print("🚀 Workflow Automation Hub Starting...")
    print("=" * 50)
    
    # Test our trigger detection
    test_scenarios = [
        {
            "trigger_source": "email",
            "raw_content": "URGENT: Need approval for budget increase of $50k",
            "trigger_type": "",
            "priority": "",
            "extracted_data": {},
            "next_action": ""
        },
        {
            "trigger_source": "slack", 
            "raw_content": "Bug report: Payment system down, users can't checkout",
            "trigger_type": "",
            "priority": "",
            "extracted_data": {},
            "next_action": ""
        }
    ]
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n📧 Processing Trigger {i}:")
        print(f"Source: {scenario['trigger_source']}")
        print(f"Content: {scenario['raw_content']}")
        
        result = detect_trigger_type(scenario)
        print(f"✅ Detected: {result['trigger_type']} | Priority: {result['priority']}")
        print(f"🔄 Next: {result['next_action']}")
        print("-" * 30)

if __name__ == "__main__":
    main()