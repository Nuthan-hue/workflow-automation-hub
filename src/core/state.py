"""
Workflow State Definitions
"""

from typing import TypedDict, List, Dict, Optional, Any
from datetime import datetime

class WorkflowState(TypedDict):
    # Trigger Information
    trigger_source: str          # "email", "slack", "webhook", "schedule"
    raw_content: str            # Original message/data
    trigger_type: str           # "support_request", "approval_needed", "data_processing"
    priority: str               # "high", "medium", "low"
    
    # Extracted Data
    extracted_data: Dict[str, Any]  # Key information extracted
    
    # Workflow Control
    next_action: str            # What should happen next
    current_step: str           # Current workflow step
    workflow_id: str            # Unique workflow identifier
    
    # Metadata
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    user_id: Optional[str]
    
    # Results
    results: List[Dict[str, Any]]   # Accumulated results
    errors: List[str]               # Any errors encountered
    status: str                     # "pending", "running", "completed", "failed"