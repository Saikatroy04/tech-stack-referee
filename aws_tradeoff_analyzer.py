"""
AWS Service Trade-off Analyzer
Neutral comparison tool that presents balanced trade-offs without recommendations
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple
from aws_service_comparison import (
    AWSServiceComparator, WorkloadRequirements, ServiceType, TrafficPattern, Priority
)


@dataclass
class ServiceTradeOff:
    """Represents trade-offs for a specific service"""
    service: ServiceType
    strengths: List[str]
    limitations: List[str]
    best_fit_scenarios: List[str]
    cost_model: str
    scaling_characteristics: str
    operational_complexity: str


class AWSTradeOffAnalyzer:
    """Analyzes and presents balanced trade-offs between AWS services"""
    
    def __init__(self):
        self.comparator = AWSServiceComparator()
    
    def analyze_trade_offs(self, requirements: WorkloadRequirements) -> Dict[ServiceType, ServiceTradeOff]:
        """Analyze trade-offs for each service given the requirements"""
        trade_offs = {}
        
        for service in [ServiceType.LAMBDA, ServiceType.ECS, ServiceType.EC2]:
            trade_offs[service] = self._analyze_service_trade_offs(service, requirements)