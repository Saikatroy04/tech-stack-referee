from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Configure OpenAI API (you can switch to other AI providers)
openai.api_key = os.getenv('OPENAI_API_KEY')

@app.route('/')
def home():
    return jsonify({
        "message": "AWS Deployment Referee API",
        "status": "active",
        "endpoints": {
            "/api/compare": "POST - Generate AWS service comparison"
        }
    })

@app.route('/api/compare', methods=['POST'])
def compare_services():
    try:
        # Get user inputs from request
        data = request.json
        app_type = data.get('appType')
        traffic = data.get('traffic')
        budget = data.get('budget')
        scalability = data.get('scalability')
        maintenance = data.get('maintenance')
        
        # Validate inputs
        if not all([app_type, traffic, budget, scalability, maintenance]):
            return jsonify({"error": "All fields are required"}), 400
        
        # Check if API key is configured
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key or api_key.startswith('your_'):
            # Demo mode - return mock data
            print("⚠️  DEMO MODE: No API key configured, returning demo data")
            comparison_result = generate_demo_comparison(app_type, traffic, budget, scalability, maintenance)
        else:
            # Real AI mode
            print("✅ Using OpenAI API to generate comparison")
            prompt = build_comparison_prompt(app_type, traffic, budget, scalability, maintenance)
            comparison_result = generate_ai_comparison(prompt)
        
        return jsonify({
            "success": True,
            "data": comparison_result
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

def build_comparison_prompt(app_type, traffic, budget, scalability, maintenance):
    """
    Build the comprehensive AWS Referee prompt based on user inputs
    """
    
    prompt = f"""You are an AWS Deployment Referee - an objective technical advisor comparing EC2, Lambda, and ECS.

USER REQUIREMENTS:
- Application Type: {app_type}
- Expected Traffic: {traffic}
- Budget Priority: {budget}
- Scalability Importance: {scalability}
- Maintenance Preference: {maintenance}

YOUR TASK:
Generate a comprehensive, objective comparison following this EXACT structure:

1. COMPARISON SUMMARY (2-3 sentences)
   - Provide a neutral overview addressing the user's specific constraints
   - No winner declaration, just contextual insights

2. DETAILED ANALYSIS
   For each service (EC2, Lambda, ECS), provide:
   
   EC2 ANALYSIS:
   Strengths: (3-4 bullet points)
   Limitations: (3-4 bullet points)
   Cost Consideration: (1 paragraph specific to {traffic} traffic)
   Scalability: (1 paragraph specific to {scalability} importance)
   Maintenance: (1 paragraph specific to {maintenance} preference)
   
   LAMBDA ANALYSIS:
   Strengths: (3-4 bullet points)
   Limitations: (3-4 bullet points)
   Cost Consideration: (1 paragraph specific to {traffic} traffic)
   Scalability: (1 paragraph specific to {scalability} importance)
   Maintenance: (1 paragraph specific to {maintenance} preference)
   
   ECS ANALYSIS:
   Strengths: (3-4 bullet points)
   Limitations: (3-4 bullet points)
   Cost Consideration: (1 paragraph specific to {traffic} traffic)
   Scalability: (1 paragraph specific to {scalability} importance)
   Maintenance: (1 paragraph specific to {maintenance} preference)

3. TRADE-OFF TABLE
   Create a comparison table with these rows:
   - Pricing Model
   - Scaling Approach
   - Cold Start Impact
   - Execution Time Limits
   - Infrastructure Control
   - Maintenance Effort
   - Best Traffic Pattern
   
   Format each row as: Feature | EC2 Value | Lambda Value | ECS Value

4. BEST-FIT SCENARIOS
   For each service, provide "Choose [Service] when you need:" followed by 4-5 specific scenarios.
   DO NOT declare a winner - present all three as valid options for different contexts.

CRITICAL RULES:
- Be objective and neutral
- Never eliminate options
- Contextualize based on user's specific inputs
- Explain trade-offs, not absolutes
- Use clear, professional language
- Make recommendations scenario-based, not absolute

Provide your response in valid JSON format with this structure:
{{
  "summary": "...",
  "ec2": {{
    "strengths": ["...", "..."],
    "limitations": ["...", "..."],
    "cost": "...",
    "scalability": "...",
    "maintenance": "..."
  }},
  "lambda": {{
    "strengths": ["...", "..."],
    "limitations": ["...", "..."],
    "cost": "...",
    "scalability": "...",
    "maintenance": "..."
  }},
  "ecs": {{
    "strengths": ["...", "..."],
    "limitations": ["...", "..."],
    "cost": "...",
    "scalability": "...",
    "maintenance": "..."
  }},
  "tradeoffs": [
    {{"feature": "Pricing Model", "ec2": "...", "lambda": "...", "ecs": "..."}},
    ...
  ],
  "bestFit": {{
    "ec2": ["...", "..."],
    "lambda": ["...", "..."],
    "ecs": ["...", "..."]
  }}
}}
"""
    
    return prompt

def generate_ai_comparison(prompt):
    """
    Call OpenAI API to generate the comparison
    You can replace this with Claude, Gemini, or any other AI service
    """
    try:
        response = openai.chat.completions.create(
            model="gpt-4o",  # or "gpt-3.5-turbo" for faster/cheaper results
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert AWS solutions architect who provides objective, balanced technical comparisons. You never show bias toward any service and always present trade-offs clearly."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2500,
            response_format={"type": "json_object"}
        )
        
        # Extract the generated comparison
        result = response.choices[0].message.content
        
        # Parse JSON response
        import json
        comparison_data = json.loads(result)
        
        return comparison_data
        
    except Exception as e:
        # Fallback to structured error
        raise Exception(f"AI generation failed: {str(e)}")

# Alternative: Use Claude API
def generate_ai_comparison_claude(prompt):
    """
    Alternative implementation using Claude
    """
    import anthropic
    
    client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
    
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    import json
    return json.loads(message.content[0].text)

def generate_demo_comparison(app_type, traffic, budget, scalability, maintenance):
    """
    Demo mode - returns DYNAMIC mock comparison based on user inputs
    """
    
    # Dynamic summary based on inputs
    summary_parts = []
    if traffic == "low":
        summary_parts.append("For sporadic, low-traffic workloads, Lambda's pay-per-use model offers significant cost advantages over EC2's fixed capacity costs.")
    elif traffic == "medium":
        summary_parts.append("With moderate traffic patterns, all three services can be cost-effective depending on your specific workload characteristics.")
    else:  # high
        summary_parts.append("For sustained high traffic, EC2 Reserved Instances and ECS typically offer better economics than Lambda's per-request pricing.")
    
    if maintenance == "minimal":
        summary_parts.append("Lambda eliminates infrastructure management entirely, while ECS Fargate reduces it, and EC2 requires full operational oversight.")
    elif maintenance == "moderate":
        summary_parts.append("ECS strikes a balance between infrastructure control and operational overhead, while Lambda minimizes ops work and EC2 maximizes control.")
    else:  # full-control
        summary_parts.append("EC2 provides complete infrastructure control for teams with strong ops capabilities, while ECS and Lambda abstract away infrastructure details.")
    
    summary = f"Analyzing {app_type} deployment with {traffic} traffic and {budget} budget priority. " + " ".join(summary_parts)
    
    # Dynamic EC2 analysis
    ec2_strengths = [
        "Complete control over infrastructure and operating system",
        "Predictable monthly costs with reserved instances" if budget != "low-cost" else "Reserved Instances can reduce costs by 30-70% for steady workloads",
        "No cold start latency - instances always running",
        "Flexible for any application architecture or framework"
    ]
    
    ec2_cost = ""
    if traffic == "low" and budget == "low-cost":
        ec2_cost = "TRADE-OFF: EC2 is expensive for low traffic since you pay for idle capacity. A t3.small running 24/7 costs ~$15/month even with zero requests."
    elif traffic == "high":
        ec2_cost = "BEST FIT: For sustained high traffic, EC2 Reserved Instances provide excellent value. A 3-year commitment can reduce costs by 60-70%."
    else:
        ec2_cost = f"With {traffic} traffic, EC2 offers predictable costs but requires capacity planning. Auto Scaling helps but you still pay for minimum baseline capacity."
    
    return {
        "summary": summary,
        "ec2": {
            "strengths": ec2_strengths,
            "limitations": [
                "Requires ongoing server maintenance and patching" if maintenance == "minimal" else "Operational overhead increases with maintenance needs",
                "Manual scaling takes 3-5 minutes to provision new instances" if scalability == "high" else "Auto Scaling is adequate for moderate traffic changes",
                "Pay for capacity even during zero traffic periods",
                "Need to manage security updates and monitoring"
            ],
            "cost": ec2_cost,
            "scalability": f"{'TRADE-OFF' if scalability == 'high' else 'ADEQUATE'}: EC2 Auto Scaling Groups take 3-5 minutes to respond to traffic spikes. {('This lag can cause performance issues during sudden traffic surges.' if scalability == 'high' else 'This is acceptable for gradual traffic changes.')}",
            "maintenance": f"{'TRADE-OFF' if maintenance == 'minimal' else 'BEST FIT'}: EC2 requires significant operational effort - OS patching, security updates, monitoring, backup management. {('This conflicts with your minimal maintenance preference.' if maintenance == 'minimal' else 'Good for teams wanting full infrastructure control.')}"
        },
        "lambda": {
            "strengths": [
                "Zero server management - fully managed by AWS",
                "Automatic scaling from 0 to thousands of concurrent executions" if scalability == "high" else "Auto-scales based on incoming requests",
                "Pay only for actual compute time (billed per 100ms)" if budget == "low-cost" else "Pay-per-use pricing model",
                "Built-in high availability across multiple availability zones"
            ],
            "limitations": [
                "Maximum 15-minute execution time per invocation",
                "Cold starts can add 100ms-3s latency to first requests" if traffic == "low" else "Cold starts less frequent with steady traffic",
                "Stateless architecture - can't maintain in-memory data",
                "Costs can escalate quickly with sustained high traffic" if traffic == "high" else "Vendor lock-in to AWS platform"
            ],
            "cost": f"{'BEST FIT' if traffic == 'low' and budget == 'low-cost' else 'TRADE-OFF' if traffic == 'high' else 'BALANCED'}: {'Lambda shines with sporadic traffic - you pay only when functions execute. Free tier covers 1M requests/month.' if traffic == 'low' else 'At high sustained traffic (millions of requests), Lambda can become more expensive than EC2 Reserved Instances.' if traffic == 'high' else 'For moderate traffic, Lambda costs are predictable and scale linearly with usage.'}",
            "scalability": f"{'BEST FIT' if scalability == 'high' else 'EXCELLENT'}: Lambda scales instantly from zero to thousands of concurrent executions. {('Perfect for unpredictable traffic spikes.' if scalability == 'high' else 'Handles traffic variation seamlessly.')}",
            "maintenance": f"{'BEST FIT' if maintenance == 'minimal' else 'EXCELLENT'}: Zero infrastructure management - AWS handles everything. You only manage code and function configuration. {('Perfect match for your minimal maintenance preference.' if maintenance == 'minimal' else 'Minimal operational overhead.')}"
        },
        "ecs": {
            "strengths": [
                "Container orchestration without Kubernetes complexity",
                "Choose between EC2 mode (more control) or Fargate mode (serverless)",
                "Deep integration with AWS services (ALB, CloudWatch, IAM)",
                "Portable containers work across different platforms"
            ],
            "limitations": [
                "Steeper learning curve - requires Docker and ECS knowledge",
                "Fargate cold starts take 30-60 seconds for new tasks" if traffic == "low" else "More complex than Lambda but simpler than raw EC2",
                "Fargate costs ~30-40% more than equivalent EC2 instances" if budget == "low-cost" else "Requires container architecture planning",
                "More configuration overhead than Lambda"
            ],
            "cost": f"{'TRADE-OFF' if budget == 'low-cost' else 'BALANCED'}: {('ECS Fargate costs more than EC2 but less than Lambda at scale. A 0.5 vCPU container costs ~$22/month running 24/7.' if traffic != 'high' else 'For high traffic, ECS on EC2 provides good cost control while Fargate adds convenience at 30-40% premium.')}",
            "scalability": f"{'GOOD FIT' if scalability == 'medium' else 'ADEQUATE'}: ECS task-based auto-scaling responds in 30-60 seconds. {('Faster than EC2, slower than Lambda - good middle ground.' if scalability == 'medium' else 'Good for container-based microservices.')}",
            "maintenance": f"{'BEST FIT' if maintenance == 'moderate' else 'BALANCED'}: {('ECS Fargate minimizes infrastructure management while giving container-level control.' if maintenance == 'minimal' else 'ECS on EC2 requires managing instances + containers, adding operational complexity.' if maintenance == 'full-control' else 'Moderate operational overhead - manage containers but Fargate handles infrastructure.')}"
        },
        "tradeoffs": [
            {
                "feature": "Pricing Model",
                "ec2": "Fixed hourly/monthly costs",
                "lambda": "Pay per request + execution time",
                "ecs": "Pay for allocated vCPU/memory"
            },
            {
                "feature": "Scaling Speed",
                "ec2": "3-5 minutes (Auto Scaling Groups)",
                "lambda": "Instant (zero to thousands)",
                "ecs": "30-60 seconds (task launch)"
            },
            {
                "feature": "Cold Start Impact",
                "ec2": "None - always running",
                "lambda": "100ms-3s for first request",
                "ecs": "30-60s for first task"
            },
            {
                "feature": "Execution Time Limits",
                "ec2": "Unlimited",
                "lambda": "15 minutes maximum",
                "ecs": "Unlimited"
            },
            {
                "feature": "Infrastructure Control",
                "ec2": "Full control (OS, network, storage)",
                "lambda": "No control - fully managed",
                "ecs": "Moderate (container config)"
            },
            {
                "feature": "Maintenance Effort",
                "ec2": "High (patching, security, monitoring)",
                "lambda": "Minimal (code only)",
                "ecs": "Medium (container management)"
            },
            {
                "feature": "Best Traffic Pattern",
                "ec2": "Consistent 24/7 workloads",
                "lambda": "Sporadic/variable workloads",
                "ecs": "Moderate/containerized workloads"
            }
        ],
        "bestFit": {
            "ec2": [
                "Your application requires persistent state or long-running processes",
                "You have consistent, predictable 24/7 traffic patterns",
                "You need full control over the OS and networking configuration",
                "You're migrating legacy applications not designed for cloud-native",
                "Your team has DevOps expertise and wants maximum customization"
            ],
            "lambda": [
                "You have highly variable or spiky traffic patterns with idle periods",
                "You want zero infrastructure maintenance burden",
                "Your workloads are event-driven and complete within 15 minutes",
                "Budget is tight and you need true pay-per-use economics",
                "You're building microservices or API backends"
            ],
            "ecs": [
                "You're already using Docker containers in your workflow",
                "You want container benefits without Kubernetes complexity",
                "You need microservices with service discovery and load balancing",
                "You want more control than Lambda but less ops than raw EC2",
                "You value container portability across environments"
            ]
        }
    }

if __name__ == '__main__':
    app.run(debug=True, port=5000)
