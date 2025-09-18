"""
Email Trigger Detection Node
"""

from typing import Dict, Any
import re
from datetime import datetime

def detect_trigger_type(state: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze incoming content to determine workflow type"""
    content = state["raw_content"].lower()
    source = state["trigger_source"]
    
    # Initialize results
    trigger_type = "unknown"
    priority = "medium"
    extracted_data = {}
    
    # Priority detection
    if any(word in content for word in ["urgent", "asap", "emergency", "critical"]):
        priority = "high"
    elif any(word in content for word in ["low priority", "when possible", "non-urgent"]):
        priority = "low"
    
    # Trigger type classification
    if any(word in content for word in ["approve", "approval", "authorize", "sign off"]):
        trigger_type = "approval_needed"
        extracted_data.update(_extract_approval_info(content))
        
    elif any(word in content for word in ["bug", "error", "issue", "problem", "broken"]):
        trigger_type = "support_request"
        priority = "high"  # Bugs are always high priority
        extracted_data.update(_extract_issue_info(content))
        
    elif any(word in content for word in ["report", "data", "analytics", "metrics"]):
        trigger_type = "data_processing"
        extracted_data.update(_extract_data_info(content))
        
    elif any(word in content for word in ["meeting", "schedule", "calendar", "appointment"]):
        trigger_type = "scheduling"
        extracted_data.update(_extract_scheduling_info(content))
    
    return {
        "trigger_type": trigger_type,
        "priority": priority,
        "extracted_data": extracted_data,
        "next_action": f"route_to_{trigger_type}_workflow",
        "current_step": "trigger_detected",
        "workflow_id": f"wf_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "status": "pending"
    }

def _extract_approval_info(content: str) -> Dict[str, Any]:
    """Extract approval-specific information"""
    info = {"requires_approval": True}
    
    # Look for amounts
    amount_match = re.search(r'\$?([\d,]+(?:\.\d{2})?)', content)
    if amount_match:
        info["amount"] = amount_match.group(1)
    
    return info

def _extract_issue_info(content: str) -> Dict[str, Any]:
    """Extract issue-specific information"""
    info = {"issue_type": "general"}
    
    if "payment" in content:
        info["issue_type"] = "payment"
    elif "login" in content:
        info["issue_type"] = "authentication"
    elif "performance" in content:
        info["issue_type"] = "performance"
    
    return info

def _extract_data_info(content: str) -> Dict[str, Any]:
    """Extract data processing information"""
    info = {"data_type": "general"}
    
    if "sales" in content:
        info["data_type"] = "sales"
    elif "user" in content:
        info["data_type"] = "user_analytics"
    elif "financial" in content:
        info["data_type"] = "financial"
    
    return info

def _extract_scheduling_info(content: str) -> Dict[str, Any]:
    """Extract scheduling information"""
    info = {"scheduling_type": "general"}
    
    # This could be enhanced with date/time parsing
    if "tomorrow" in content:
        info["urgency"] = "next_day"
    elif "next week" in content:
        info["urgency"] = "next_week"
    
    return info