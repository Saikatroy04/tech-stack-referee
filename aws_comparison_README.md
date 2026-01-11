# AWS Service Comparison Tool

A comprehensive rule-based comparison engine for AWS EC2, Lambda, and ECS services based on traffic patterns, cost considerations, scalability requirements, and maintenance overhead.

## 🎯 Overview

This tool helps you make informed decisions about which AWS compute service (EC2, Lambda, or ECS) best fits your workload requirements. It uses a sophisticated scoring system that evaluates multiple criteria and provides detailed reasoning for its recommendations.

## 📋 Features

- **Multi-criteria Analysis**: Evaluates services based on traffic, cost, scalability, and maintenance
- **Customizable Weights**: Adjust the importance of different criteria based on your priorities
- **Rule-based Logic**: Transparent decision-making process with detailed reasoning
- **Multiple Interfaces**: Command-line, web interface, and programmatic API
- **Comprehensive Testing**: Full test suite to validate comparison logic
- **Sample Scenarios**: Pre-built scenarios for common use cases

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- No external dependencies required for core functionality

### Basic Usage

1. **Command Line Interface**:
```bash
python aws_comparison_cli.py
```

2. **Web Interface**:
Open `web_interface.html` in your browser for a user-friendly GUI.

3. **Programmatic Usage**:
```python
from aws_service_comparison import AWSServiceComparator, WorkloadRequirements, TrafficPattern, Priority

# Define your workload
requirements = WorkloadRequirements(
    requests_per_second=100,
    traffic_pattern=TrafficPattern.SPORADIC,
    execution_time_ms=5000,
    monthly_budget=500,
    cost_priority=Priority.HIGH,
    max_concurrent_requests=200,
    scaling_speed_requirement=Priority.MEDIUM,
    team_size=3,
    devops_expertise=Priority.LOW,
    maintenance_tolerance=Priority.LOW
)

# Run comparison
comparator = AWSServiceComparator()
results = comparator.compare_services(requirements)

# Get recommendation report
report = comparator.generate_recommendation_report(requirements)
print(report)
```

## 📊 Evaluation Criteria

### Traffic Patterns
- **Low Consistent**: Steady, predictable low traffic
- **High Consistent**: Steady, predictable high traffic  
- **Sporadic**: Irregular, unpredictable traffic
- **Burst**: Sudden spikes in traffic
- **Predictable Peaks**: Regular traffic patterns with known peak times

### Cost Factors
- Monthly budget constraints
- Pay-per-use vs. reserved capacity models
- Idle time costs
- Scaling economics

### Scalability Requirements
- Maximum concurrent requests
- Scaling speed requirements (how quickly you need to scale)
- Automatic vs. manual scaling preferences

### Maintenance Overhead
- Team size and expertise
- Operational complexity tolerance
- Infrastructure management preferences

## 🔧 Configuration

### Custom Weights

Adjust the importance of different criteria:

```python
comparator = AWSServiceComparator()
comparator.set_weights(
    traffic=0.3,      # 30% importance
    cost=0.4,         # 40% importance  
    scalability=0.2,  # 20% importance
    maintenance=0.1   # 10% importance
)
```

### Configuration File

Modify `comparison_config.json` to customize scoring rules:

```json
{
  "evaluation_weights": {
    "traffic": 0.25,
    "cost": 0.25,
    "scalability": 0.25,
    "maintenance": 0.25
  },
  "service_rules": {
    "lambda": {
      "traffic_rules": {
        "sporadic_burst_bonus": 40,
        "execution_time_thresholds": {
          "excellent": 60000,
          "good": 300000
        }
      }
    }
  }
}
```

## 📈 Service Comparison Logic

### AWS Lambda
**Best for:**
- Sporadic or burst traffic patterns
- Short execution times (< 15 minutes)
- Small teams with limited DevOps expertise
- Cost-sensitive applications with variable usage
- Applications requiring instant scaling

**Scoring Factors:**
- ✅ Excellent for sporadic/burst traffic (+40 points)
- ✅ No idle costs (+30 points)
- ✅ Instant scaling (+40 points)
- ✅ Minimal maintenance (+45 points)
- ❌ Execution time limits (-30 points for >15min)
- ❌ Concurrency limits at high scale

### AWS ECS
**Best for:**
- Consistent traffic patterns
- Containerized applications
- Teams with moderate DevOps skills
- Balanced control and managed services
- Predictable scaling requirements

**Scoring Factors:**
- ✅ Good for consistent traffic (+40 points)
- ✅ Container orchestration benefits (+30 points)
- ✅ Balanced operational overhead (+25 points)
- ✅ Good scaling capabilities (+35 points)
- ❌ Some operational complexity (-15 points)
- ❌ Requires container expertise

### AWS EC2
**Best for:**
- High consistent traffic
- Maximum flexibility requirements
- Large teams with strong DevOps expertise
- Custom infrastructure needs
- High utilization workloads

**Scoring Factors:**
- ✅ Best for high consistent traffic (+35 points)
- ✅ Maximum flexibility (+35 points)
- ✅ Cost-effective at high utilization (+40 points)
- ✅ No execution time limits (+30 points)
- ❌ High maintenance overhead (-35 points)
- ❌ Slower scaling (-20 points)
- ❌ Requires significant expertise

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_comparison_logic.py
```

Test scenarios include:
- Lambda preference for sporadic traffic
- EC2 preference for high consistent traffic
- Execution time limit handling
- Cost optimization scenarios
- Maintenance tolerance impact
- Team size considerations
- Edge cases and boundary conditions

## 📝 Sample Scenarios

### Startup API
```python
startup_api = WorkloadRequirements(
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
)
# Result: Lambda recommended (minimal ops, cost-effective for sporadic traffic)
```

### Enterprise Web Application
```python
enterprise_app = WorkloadRequirements(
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
)
# Result: ECS or EC2 recommended (handles high consistent traffic efficiently)
```

### Batch Processing
```python
batch_processing = WorkloadRequirements(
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
# Result: ECS recommended (handles longer execution times, good for batch workloads)
```

## 🔍 Understanding the Scores

Each service receives scores (0-100) in four categories:

- **Traffic Score**: How well the service handles your traffic pattern
- **Cost Score**: Cost efficiency for your usage pattern
- **Scalability Score**: Ability to meet your scaling requirements  
- **Maintenance Score**: Operational overhead considerations

The **Total Score** is a weighted average based on your specified priorities.

## 📊 Output Interpretation

### Recommendation Report Format
```
AWS Service Recommendation Report
========================================

Workload Requirements:
  • Traffic: 100 RPS, sporadic
  • Execution time: 5000ms
  • Budget: $500/month
  • Max concurrent: 200
  • Team size: 3
  • DevOps expertise: MEDIUM

Service Rankings:
1. LAMBDA (Score: 87.5/100)
   Traffic: 85 | Cost: 90 | Scalability: 85 | Maintenance: 90

2. ECS (Score: 72.3/100)
   Traffic: 70 | Cost: 75 | Scalability: 80 | Maintenance: 65

3. EC2 (Score: 65.8/100)
   Traffic: 75 | Cost: 70 | Scalability: 70 | Maintenance: 45

Recommended Service: LAMBDA
------------------------------
  • Traffic: Lambda ideal for sporadic traffic patterns
  • Cost: Pay-per-use ideal for sporadic traffic
  • Scalability: Lambda provides near-instant scaling
  • Maintenance: Lambda requires minimal operational overhead
```

## 🛠️ Customization

### Adding New Rules

Extend the comparison logic by modifying the evaluation methods:

```python
def evaluate_custom_criteria(self, requirements, service):
    score = 0.0
    reasons = []
    
    # Add your custom logic here
    if service == ServiceType.LAMBDA and requirements.custom_factor:
        score += 20
        reasons.append("Custom factor benefits Lambda")
    
    return score, reasons
```

### New Traffic Patterns

Add new traffic patterns to the `TrafficPattern` enum:

```python
class TrafficPattern(Enum):
    LOW_CONSISTENT = "low_consistent"
    HIGH_CONSISTENT = "high_consistent"
    SPORADIC = "sporadic"
    BURST = "burst"
    PREDICTABLE_PEAKS = "predictable_peaks"
    SEASONAL = "seasonal"  # New pattern
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For questions or issues:
1. Check the test cases for usage examples
2. Review the sample scenarios
3. Examine the configuration file for customization options
4. Run the CLI tool with sample data to understand the output format

## 🔮 Future Enhancements

- Integration with AWS Cost Calculator API
- Real-time AWS pricing data
- Support for additional AWS services (Fargate, Batch, etc.)
- Machine learning-based recommendation refinement
- Integration with AWS Well-Architected Framework
- Performance benchmarking data integration