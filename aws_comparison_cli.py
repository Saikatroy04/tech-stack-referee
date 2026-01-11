#!/usr/bin/env python3
"""
AWS Service Comparison CLI
Interactive command-line interface for comparing EC2, Lambda, and ECS
"""

import json
import sys
from aws_service_comparison import (
    AWSServiceComparator, WorkloadRequirements, TrafficPattern, Priority,
    create_sample_scenarios
)


def get_user_input():
    """Interactive input collection for workload requirements"""
    print("AWS Service Comparison Tool")
    print("=" * 40)
    print("Please provide your workload requirements:\n")
    
    # Traffic requirements
    print("1. Traffic Requirements:")
    rps = int(input("   Expected requests per second: "))
    
    print("\n   Traffic patterns:")
    patterns = list(TrafficPattern)
    for i, pattern in enumerate(patterns, 1):
        print(f"   {i}. {pattern.value.replace('_', ' ').title()}")
    
    pattern_choice = int(input("   Select traffic pattern (1-5): ")) - 1
    traffic_pattern = patterns[pattern_choice]
    
    exec_time = int(input("   Average execution time (milliseconds): "))
    
    # Cost requirements
    print("\n2. Cost Requirements:")
    budget = float(input("   Monthly budget ($): "))
    
    print("   Cost priority (1=Low, 2=Medium, 3=High, 4=Critical): ")
    cost_priority = Priority(int(input("   Priority: ")))
    
    # Scalability requirements
    print("\n3. Scalability Requirements:")
    max_concurrent = int(input("   Maximum concurrent requests: "))
    
    print("   Scaling speed priority (1=Low, 2=Medium, 3=High, 4=Critical): ")
    scaling_speed = Priority(int(input("   Priority: ")))
    
    # Team and maintenance
    print("\n4. Team & Maintenance:")
    team_size = int(input("   Team size: "))
    
    print("   DevOps expertise (1=Low, 2=Medium, 3=High, 4=Critical): ")
    devops_expertise = Priority(int(input("   Expertise level: ")))
    
    print("   Maintenance tolerance (1=Low, 2=Medium, 3=High, 4=Critical): ")
    maintenance_tolerance = Priority(int(input("   Tolerance: ")))
    
    return WorkloadRequirements(
        requests_per_second=rps,
        traffic_pattern=traffic_pattern,
        execution_time_ms=exec_time,
        monthly_budget=budget,
        cost_priority=cost_priority,
        max_concurrent_requests=max_concurrent,
        scaling_speed_requirement=scaling_speed,
        team_size=team_size,
        devops_expertise=devops_expertise,
        maintenance_tolerance=maintenance_tolerance
    )


def customize_weights():
    """Allow user to customize evaluation weights"""
    print("\nCustomize Evaluation Weights (must sum to 1.0):")
    print("Current weights: Traffic=0.25, Cost=0.25, Scalability=0.25, Maintenance=0.25")
    
    customize = input("Do you want to customize weights? (y/n): ").lower()
    if customize != 'y':
        return None
    
    traffic = float(input("Traffic weight (0.0-1.0): "))
    cost = float(input("Cost weight (0.0-1.0): "))
    scalability = float(input("Scalability weight (0.0-1.0): "))
    maintenance = float(input("Maintenance weight (0.0-1.0): "))
    
    total = traffic + cost + scalability + maintenance
    if abs(total - 1.0) > 0.01:
        print(f"Warning: Weights sum to {total}, normalizing to 1.0")
    
    return traffic, cost, scalability, maintenance


def run_sample_scenarios():
    """Run predefined sample scenarios"""
    print("Running Sample Scenarios")
    print("=" * 40)
    
    comparator = AWSServiceComparator()
    scenarios = create_sample_scenarios()
    
    for scenario_name, requirements in scenarios.items():
        print(f"\n{'='*60}")
        print(f"SCENARIO: {scenario_name.upper()}")
        print('='*60)
        
        report = comparator.generate_recommendation_report(requirements)
        print(report)
        
        input("\nPress Enter to continue to next scenario...")


def export_results(requirements, comparator):
    """Export results to JSON file"""
    scores = comparator.compare_services(requirements)
    
    export_data = {
        "requirements": {
            "requests_per_second": requirements.requests_per_second,
            "traffic_pattern": requirements.traffic_pattern.value,
            "execution_time_ms": requirements.execution_time_ms,
            "monthly_budget": requirements.monthly_budget,
            "cost_priority": requirements.cost_priority.name,
            "max_concurrent_requests": requirements.max_concurrent_requests,
            "scaling_speed_requirement": requirements.scaling_speed_requirement.name,
            "team_size": requirements.team_size,
            "devops_expertise": requirements.devops_expertise.name,
            "maintenance_tolerance": requirements.maintenance_tolerance.name
        },
        "evaluation_weights": comparator.weights,
        "results": []
    }
    
    for score in scores:
        export_data["results"].append({
            "service": score.service.value,
            "scores": {
                "traffic": score.traffic_score,
                "cost": score.cost_score,
                "scalability": score.scalability_score,
                "maintenance": score.maintenance_score,
                "total": score.total_score
            },
            "reasoning": score.reasoning
        })
    
    filename = "aws_comparison_results.json"
    with open(filename, 'w') as f:
        json.dump(export_data, f, indent=2)
    
    print(f"\nResults exported to {filename}")


def main():
    """Main CLI interface"""
    if len(sys.argv) > 1 and sys.argv[1] == "--samples":
        run_sample_scenarios()
        return
    
    print("Choose an option:")
    print("1. Interactive comparison")
    print("2. Run sample scenarios")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ")
    
    if choice == "1":
        # Interactive mode
        requirements = get_user_input()
        
        # Optional weight customization
        weights = customize_weights()
        
        # Run comparison
        comparator = AWSServiceComparator()
        if weights:
            comparator.set_weights(*weights)
        
        print("\n" + "="*60)
        print("ANALYSIS RESULTS")
        print("="*60)
        
        report = comparator.generate_recommendation_report(requirements)
        print(report)
        
        # Optional export
        export_choice = input("\nExport results to JSON? (y/n): ").lower()
        if export_choice == 'y':
            export_results(requirements, comparator)
    
    elif choice == "2":
        run_sample_scenarios()
    
    elif choice == "3":
        print("Goodbye!")
        return
    
    else:
        print("Invalid choice. Please run again.")


if __name__ == "__main__":
    main()