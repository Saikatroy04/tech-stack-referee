"""
AWS Service Comparison Engine
Rule-based logic for comparing EC2, Lambda, and ECS based on:
- Traffic patterns
- Cost considerations
- Scalability requirements
- Maintenance overhead
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Tuple
import json


class ServiceType(Enum):
    EC2 = "ec2"
    LAMBDA = "lambda"
    ECS = "ecs"


class TrafficPattern(Enum):
    LOW_CONSISTENT = "low_consistent"
    HIGH_CONSISTENT = "high_consistent"
    SPORADIC = "sporadic"
    BURST = "burst"
    PREDICTABLE_PEAKS = "predictable_peaks"


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4
    
    def __lt__(self, other):
        if self.__class__ is other.__class__:
            return self.value < other.value
        return NotImplemented
    
    def __le__(self, other):
        if self.__class__ is other.__class__:
            return self.value <= other.value
        return NotImplemented
    
    def __gt__(self, other):
        if self.__class__ is other.__class__:
            return self.value > other.value
        return NotImplemented
    
    def __ge__(self, other):
        if self.__class__ is other.__class__:
            return self.value >= other.value
        return NotImplemented


@dataclass
class WorkloadRequirements:
    """Define workload characteristics for comparison"""
    # Traffic
    requests_per_second: int
    traffic_pattern: TrafficPattern
    execution_time_ms: int
    
    # Cost constraints
    monthly_budget: float
    cost_priority: Priority
    
    # Scalability
    max_concurrent_requests: int
    scaling_speed_requirement: Priority  # How fast scaling needs to happen
    
    # Maintenance
    team_size: int
    devops_expertise: Priority
    maintenance_tolerance: Priority  # How much maintenance overhead is acceptable


@dataclass
class ServiceScore:
    """Scoring for each service across different criteria"""
    service: ServiceType
    traffic_score: float
    cost_score: float
    scalability_score: float
    maintenance_score: float
    total_score: float
    reasoning: List[str]


class AWSServiceComparator:
    """Rule-based comparison engine for AWS services"""
    
    def __init__(self):
        self.weights = {
            'traffic': 0.25,
            'cost': 0.25,
            'scalability': 0.25,
            'maintenance': 0.25
        }
    
    def set_weights(self, traffic: float, cost: float, scalability: float, maintenance: float):
        """Adjust importance weights for different criteria"""
        total = traffic + cost + scalability + maintenance
        self.weights = {
            'traffic': traffic / total,
            'cost': cost / total,
            'scalability': scalability / total,
            'maintenance': maintenance / total
        }
    
    def evaluate_traffic_fit(self, requirements: WorkloadRequirements, service: ServiceType) -> Tuple[float, List[str]]:
        """Evaluate how well each service handles the traffic pattern"""
        score = 0.0
        reasons = []
        
        rps = requirements.requests_per_second
        pattern = requirements.traffic_pattern
        exec_time = requirements.execution_time_ms
        
        if service == ServiceType.LAMBDA:
            # Lambda excels at sporadic and burst traffic
            if pattern in [TrafficPattern.SPORADIC, TrafficPattern.BURST]:
                score += 40
                reasons.append("Lambda ideal for sporadic/burst traffic patterns")
            elif pattern == TrafficPattern.PREDICTABLE_PEAKS:
                score += 30
                reasons.append("Lambda good for predictable peaks with provisioned concurrency")
            else:
                score += 10
                reasons.append("Lambda less optimal for consistent high traffic")
            
            # Execution time considerations
            if exec_time < 60000:  # < 1 minute
                score += 30
                reasons.append("Execution time well within Lambda limits")
            elif exec_time < 300000:  # < 5 minutes
                score += 20
                reasons.append("Execution time acceptable for Lambda")
            else:
                score += 0
                reasons.append("Execution time too long for Lambda (15min limit)")
            
            # RPS considerations
            if rps < 100:
                score += 30
                reasons.append("Low RPS ideal for Lambda cost model")
            elif rps < 1000:
                score += 20
                reasons.append("Moderate RPS manageable with Lambda")
            else:
                score += 10
                reasons.append("High RPS may hit Lambda concurrency limits")
        
        elif service == ServiceType.ECS:
            # ECS good for consistent traffic and containerized apps
            if pattern in [TrafficPattern.HIGH_CONSISTENT, TrafficPattern.PREDICTABLE_PEAKS]:
                score += 40
                reasons.append("ECS excellent for consistent high traffic")
            elif pattern == TrafficPattern.LOW_CONSISTENT:
                score += 30
                reasons.append("ECS good for consistent traffic, may be over-provisioned")
            else:
                score += 20
                reasons.append("ECS can handle variable traffic with auto-scaling")
            
            # No execution time limits
            score += 30
            reasons.append("No execution time constraints with ECS")
            
            # RPS handling
            if rps > 500:
                score += 30
                reasons.append("ECS handles high RPS efficiently")
            elif rps > 100:
                score += 25
                reasons.append("ECS good for moderate RPS")
            else:
                score += 15
                reasons.append("ECS may be over-engineered for low RPS")
        
        elif service == ServiceType.EC2:
            # EC2 most flexible but requires more management
            if pattern == TrafficPattern.HIGH_CONSISTENT:
                score += 35
                reasons.append("EC2 excellent for high consistent traffic")
            elif pattern in [TrafficPattern.LOW_CONSISTENT, TrafficPattern.PREDICTABLE_PEAKS]:
                score += 30
                reasons.append("EC2 good for predictable traffic patterns")
            else:
                score += 25
                reasons.append("EC2 flexible but requires custom scaling logic")
            
            # No execution time limits
            score += 30
            reasons.append("No execution time constraints with EC2")
            
            # RPS handling
            if rps > 1000:
                score += 30
                reasons.append("EC2 can handle very high RPS with proper setup")
            elif rps > 100:
                score += 25
                reasons.append("EC2 good for moderate to high RPS")
            else:
                score += 20
                reasons.append("EC2 may be over-provisioned for low RPS")
        
        return min(score, 100.0), reasons
    
    def evaluate_cost_efficiency(self, requirements: WorkloadRequirements, service: ServiceType) -> Tuple[float, List[str]]:
        """Evaluate cost efficiency for each service"""
        score = 0.0
        reasons = []
        
        rps = requirements.requests_per_second
        pattern = requirements.traffic_pattern
        exec_time = requirements.execution_time_ms
        budget = requirements.monthly_budget
        
        if service == ServiceType.LAMBDA:
            # Lambda cost model: pay per request + execution time
            if pattern in [TrafficPattern.SPORADIC, TrafficPattern.BURST]:
                score += 40
                reasons.append("Lambda pay-per-use ideal for sporadic traffic")
            elif rps < 100:
                score += 35
                reasons.append("Lambda cost-effective for low request volumes")
            else:
                score += 15
                reasons.append("Lambda can become expensive at high volumes")
            
            if exec_time < 30000:  # < 30 seconds
                score += 30
                reasons.append("Short execution time minimizes Lambda costs")
            else:
                score += 20
                reasons.append("Longer execution time increases Lambda costs")
            
            # No idle costs
            score += 30
            reasons.append("No costs when not executing")
        
        elif service == ServiceType.ECS:
            # ECS: Pay for underlying compute + some overhead
            if pattern in [TrafficPattern.HIGH_CONSISTENT, TrafficPattern.PREDICTABLE_PEAKS]:
                score += 35
                reasons.append("ECS cost-effective for consistent workloads")
            elif rps > 200:
                score += 30
                reasons.append("ECS economies of scale benefit high-volume workloads")
            else:
                score += 20
                reasons.append("ECS may have idle costs for low traffic")
            
            # Fargate vs EC2 considerations
            if budget > 1000:
                score += 25
                reasons.append("ECS Fargate reduces operational overhead")
            else:
                score += 30
                reasons.append("ECS on EC2 more cost-effective for budget constraints")
        
        elif service == ServiceType.EC2:
            # EC2: Most cost-effective for high utilization
            if pattern == TrafficPattern.HIGH_CONSISTENT:
                score += 40
                reasons.append("EC2 most cost-effective for high consistent usage")
            elif rps > 500:
                score += 35
                reasons.append("EC2 economies of scale for high-volume workloads")
            else:
                score += 15
                reasons.append("EC2 has idle costs even during low usage")
            
            # Reserved instances and spot pricing
            if budget > 500:
                score += 25
                reasons.append("Reserved instances provide significant savings")
            else:
                score += 30
                reasons.append("Spot instances can reduce costs dramatically")
        
        return min(score, 100.0), reasons
    
    def evaluate_scalability(self, requirements: WorkloadRequirements, service: ServiceType) -> Tuple[float, List[str]]:
        """Evaluate scalability characteristics"""
        score = 0.0
        reasons = []
        
        max_concurrent = requirements.max_concurrent_requests
        scaling_speed = requirements.scaling_speed_requirement
        
        if service == ServiceType.LAMBDA:
            # Lambda: Near-instant scaling but with limits
            if scaling_speed in [Priority.HIGH, Priority.CRITICAL]:
                score += 40
                reasons.append("Lambda provides near-instant scaling")
            else:
                score += 35
                reasons.append("Lambda scaling speed excellent")
            
            if max_concurrent < 1000:
                score += 35
                reasons.append("Lambda handles moderate concurrency well")
            elif max_concurrent < 10000:
                score += 25
                reasons.append("Lambda can handle high concurrency with limits")
            else:
                score += 10
                reasons.append("Lambda may hit account-level concurrency limits")
            
            # Automatic scaling
            score += 25
            reasons.append("Fully automatic scaling with no configuration")
        
        elif service == ServiceType.ECS:
            # ECS: Good scaling with some delay
            if scaling_speed == Priority.CRITICAL:
                score += 25
                reasons.append("ECS scaling has some delay for new tasks")
            elif scaling_speed == Priority.HIGH:
                score += 35
                reasons.append("ECS scaling speed good for most use cases")
            else:
                score += 40
                reasons.append("ECS scaling adequate for normal requirements")
            
            if max_concurrent > 1000:
                score += 35
                reasons.append("ECS handles high concurrency efficiently")
            else:
                score += 30
                reasons.append("ECS good for moderate concurrency")
            
            # Service auto-scaling
            score += 25
            reasons.append("Application Auto Scaling provides good automation")
        
        elif service == ServiceType.EC2:
            # EC2: Most flexible but slowest scaling
            if scaling_speed == Priority.CRITICAL:
                score += 15
                reasons.append("EC2 scaling slowest due to instance launch time")
            elif scaling_speed == Priority.HIGH:
                score += 25
                reasons.append("EC2 scaling can be optimized but still has delays")
            else:
                score += 35
                reasons.append("EC2 scaling adequate for normal requirements")
            
            # Highest capacity potential
            score += 35
            reasons.append("EC2 provides highest capacity and flexibility")
            
            # Custom scaling logic required
            score += 20
            reasons.append("Requires custom auto-scaling configuration")
        
        return min(score, 100.0), reasons
    
    def evaluate_maintenance_overhead(self, requirements: WorkloadRequirements, service: ServiceType) -> Tuple[float, List[str]]:
        """Evaluate maintenance and operational overhead"""
        score = 0.0
        reasons = []
        
        team_size = requirements.team_size
        devops_expertise = requirements.devops_expertise
        maintenance_tolerance = requirements.maintenance_tolerance
        
        if service == ServiceType.LAMBDA:
            # Lambda: Minimal maintenance overhead
            score += 45
            reasons.append("Lambda requires minimal operational overhead")
            
            if devops_expertise in [Priority.LOW, Priority.MEDIUM]:
                score += 30
                reasons.append("Lambda ideal for teams with limited DevOps expertise")
            else:
                score += 25
                reasons.append("Lambda simplifies operations even for expert teams")
            
            if team_size < 5:
                score += 25
                reasons.append("Lambda perfect for small teams")
            else:
                score += 20
                reasons.append("Lambda reduces operational burden for larger teams")
        
        elif service == ServiceType.ECS:
            # ECS: Moderate maintenance overhead
            if maintenance_tolerance in [Priority.MEDIUM, Priority.HIGH]:
                score += 30
                reasons.append("ECS maintenance overhead acceptable")
            else:
                score += 20
                reasons.append("ECS requires more maintenance than serverless")
            
            if devops_expertise >= Priority.MEDIUM:
                score += 30
                reasons.append("ECS manageable with moderate DevOps skills")
            else:
                score += 15
                reasons.append("ECS may be challenging for teams with limited expertise")
            
            if team_size >= 3:
                score += 25
                reasons.append("ECS suitable for teams that can handle container operations")
            else:
                score += 15
                reasons.append("ECS may overwhelm very small teams")
        
        elif service == ServiceType.EC2:
            # EC2: Highest maintenance overhead
            if maintenance_tolerance == Priority.HIGH:
                score += 25
                reasons.append("EC2 suitable when high maintenance is acceptable")
            elif maintenance_tolerance == Priority.MEDIUM:
                score += 20
                reasons.append("EC2 maintenance overhead may be challenging")
            else:
                score += 10
                reasons.append("EC2 maintenance overhead likely too high")
            
            if devops_expertise >= Priority.HIGH:
                score += 30
                reasons.append("EC2 manageable with strong DevOps expertise")
            else:
                score += 10
                reasons.append("EC2 requires significant operational expertise")
            
            if team_size >= 5:
                score += 25
                reasons.append("EC2 suitable for larger teams with dedicated ops")
            else:
                score += 10
                reasons.append("EC2 may overwhelm smaller teams")
        
        return min(score, 100.0), reasons
    
    def compare_services(self, requirements: WorkloadRequirements) -> List[ServiceScore]:
        """Compare all services and return ranked results"""
        services = [ServiceType.EC2, ServiceType.LAMBDA, ServiceType.ECS]
        scores = []
        
        for service in services:
            traffic_score, traffic_reasons = self.evaluate_traffic_fit(requirements, service)
            cost_score, cost_reasons = self.evaluate_cost_efficiency(requirements, service)
            scalability_score, scalability_reasons = self.evaluate_scalability(requirements, service)
            maintenance_score, maintenance_reasons = self.evaluate_maintenance_overhead(requirements, service)
            
            # Calculate weighted total score
            total_score = (
                traffic_score * self.weights['traffic'] +
                cost_score * self.weights['cost'] +
                scalability_score * self.weights['scalability'] +
                maintenance_score * self.weights['maintenance']
            )
            
            all_reasons = (
                [f"Traffic: {r}" for r in traffic_reasons] +
                [f"Cost: {r}" for r in cost_reasons] +
                [f"Scalability: {r}" for r in scalability_reasons] +
                [f"Maintenance: {r}" for r in maintenance_reasons]
            )
            
            scores.append(ServiceScore(
                service=service,
                traffic_score=traffic_score,
                cost_score=cost_score,
                scalability_score=scalability_score,
                maintenance_score=maintenance_score,
                total_score=total_score,
                reasoning=all_reasons
            ))
        
        # Sort by total score (highest first)
        return sorted(scores, key=lambda x: x.total_score, reverse=True)
    
    def generate_comparison_report(self, requirements: WorkloadRequirements) -> str:
        """Generate a balanced comparison report showing trade-offs"""
        scores = self.compare_services(requirements)
        
        report = []
        report.append("AWS Service Trade-off Analysis")
        report.append("=" * 40)
        report.append("")
        
        # Requirements summary
        report.append("Your Workload Profile:")
        report.append(f"  • Traffic: {requirements.requests_per_second} RPS, {requirements.traffic_pattern.value.replace('_', ' ')}")
        report.append(f"  • Execution time: {requirements.execution_time_ms}ms")
        report.append(f"  • Budget: ${requirements.monthly_budget}/month")
        report.append(f"  • Max concurrent: {requirements.max_concurrent_requests}")
        report.append(f"  • Team size: {requirements.team_size}")
        report.append(f"  • DevOps expertise: {requirements.devops_expertise.name}")
        report.append("")
        
        # Scoring weights
        report.append("Your Priorities:")
        for criterion, weight in self.weights.items():
            report.append(f"  • {criterion.title()}: {weight:.1%}")
        report.append("")
        
        # Service comparison with trade-offs
        report.append("Service Comparison & Trade-offs:")
        report.append("")
        
        for i, score in enumerate(scores, 1):
            service_name = score.service.value.upper()
            report.append(f"{i}. {service_name} (Overall Score: {score.total_score:.1f}/100)")
            report.append(f"   Traffic: {score.traffic_score:.1f} | Cost: {score.cost_score:.1f} | "
                         f"Scalability: {score.scalability_score:.1f} | Maintenance: {score.maintenance_score:.1f}")
            report.append("")
            
            # Categorize reasons into strengths and considerations
            strengths, considerations = self._categorize_trade_offs(score.reasoning)
            
            if strengths:
                report.append("   ✅ Strengths:")
                for strength in strengths:
                    report.append(f"      • {strength}")
            
            if considerations:
                report.append("   ⚠️  Considerations:")
                for consideration in considerations:
                    report.append(f"      • {consideration}")
            
            report.append("")
        
        # Decision guidance instead of recommendation
        report.append("Decision Guidance:")
        report.append("-" * 20)
        report.append(self._generate_decision_guidance(scores, requirements))
        
        return "\n".join(report)
    
    def _categorize_trade_offs(self, reasoning: List[str]) -> tuple[List[str], List[str]]:
        """Categorize reasoning into strengths and considerations"""
        strengths = []
        considerations = []
        
        # Keywords that indicate positive aspects
        positive_keywords = ['ideal', 'excellent', 'good', 'perfect', 'efficient', 'cost-effective', 
                           'minimal', 'automatic', 'instant', 'suitable', 'handles', 'benefits']
        
        # Keywords that indicate trade-offs or limitations
        negative_keywords = ['requires', 'may be', 'can become', 'has some', 'challenging', 
                           'overhead', 'limits', 'constraints', 'penalty', 'expensive']
        
        for reason in reasoning:
            reason_lower = reason.lower()
            
            # Check for negative indicators first (more specific)
            if any(keyword in reason_lower for keyword in negative_keywords):
                considerations.append(reason.split(': ', 1)[-1])  # Remove category prefix
            elif any(keyword in reason_lower for keyword in positive_keywords):
                strengths.append(reason.split(': ', 1)[-1])  # Remove category prefix
            else:
                # Default to considerations for neutral statements
                considerations.append(reason.split(': ', 1)[-1])
        
        return strengths, considerations
    
    def _generate_decision_guidance(self, scores: List[ServiceScore], requirements: WorkloadRequirements) -> str:
        """Generate neutral decision guidance based on trade-offs"""
        guidance = []
        
        # Analyze score differences
        top_score = scores[0].total_score
        second_score = scores[1].total_score if len(scores) > 1 else 0
        score_gap = top_score - second_score
        
        if score_gap < 10:
            guidance.append("The services are closely matched for your requirements. Consider these factors:")
        else:
            guidance.append("There are clear differences between services for your use case:")
        
        guidance.append("")
        
        # Provide specific guidance based on workload characteristics
        if requirements.traffic_pattern in [TrafficPattern.SPORADIC, TrafficPattern.BURST]:
            guidance.append("• For unpredictable traffic: Lambda offers pay-per-use pricing but has execution limits")
            guidance.append("• For consistent availability: ECS/EC2 provide always-on capacity but with idle costs")
        
        if requirements.execution_time_ms > 300000:  # > 5 minutes
            guidance.append("• Long-running processes: EC2/ECS have no time limits, Lambda is capped at 15 minutes")
        
        if requirements.team_size <= 3:
            guidance.append("• Small teams: Lambda reduces operational overhead but limits customization")
            guidance.append("• Growing teams: EC2/ECS offer more control but require more expertise")
        
        if requirements.monthly_budget < 500:
            guidance.append("• Budget constraints: Lambda's pay-per-use can be cost-effective for low usage")
            guidance.append("• Predictable costs: EC2 reserved instances offer budget certainty")
        
        guidance.append("")
        guidance.append("Consider running a pilot with your top choice to validate assumptions about:")
        guidance.append("• Actual costs under real usage patterns")
        guidance.append("• Performance characteristics with your specific workload")
        guidance.append("• Operational overhead for your team")
        
        return "\n".join(guidance)


def create_sample_scenarios():
    """Create sample workload scenarios for testing"""
    scenarios = {
        "startup_api": WorkloadRequirements(
            requests_per_second=50,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=2000,
            monthly_budget=200,
            cost_priority=Priority.HIGH,
            max_concurrent_requests=100,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.LOW
        ),
        
        "enterprise_web_app": WorkloadRequirements(
            requests_per_second=2000,
            traffic_pattern=TrafficPattern.HIGH_CONSISTENT,
            execution_time_ms=500,
            monthly_budget=5000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=5000,
            scaling_speed_requirement=Priority.HIGH,
            team_size=10,
            devops_expertise=Priority.HIGH,
            maintenance_tolerance=Priority.MEDIUM
        ),
        
        "batch_processing": WorkloadRequirements(
            requests_per_second=10,
            traffic_pattern=TrafficPattern.BURST,
            execution_time_ms=180000,  # 3 minutes
            monthly_budget=1000,
            cost_priority=Priority.HIGH,
            max_concurrent_requests=50,
            scaling_speed_requirement=Priority.LOW,
            team_size=3,
            devops_expertise=Priority.MEDIUM,
            maintenance_tolerance=Priority.MEDIUM
        )
    }
    
    return scenarios


if __name__ == "__main__":
    # Example usage
    comparator = AWSServiceComparator()
    scenarios = create_sample_scenarios()
    
    for scenario_name, requirements in scenarios.items():
        print(f"\n{'='*60}")
        print(f"SCENARIO: {scenario_name.upper()}")
        print('='*60)
        
        report = comparator.generate_recommendation_report(requirements)
        print(report)
        print("\n")