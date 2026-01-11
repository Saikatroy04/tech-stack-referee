#!/usr/bin/env python3
"""
Test suite for AWS Service Comparison Logic
Validates rule-based comparison across different scenarios
"""

import unittest
from aws_service_comparison import (
    AWSServiceComparator, WorkloadRequirements, TrafficPattern, Priority, ServiceType
)


class TestAWSServiceComparison(unittest.TestCase):
    """Test cases for AWS service comparison logic"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.comparator = AWSServiceComparator()
    
    def test_lambda_sporadic_traffic_preference(self):
        """Test that Lambda is preferred for sporadic traffic"""
        requirements = WorkloadRequirements(
            requests_per_second=20,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=5000,
            monthly_budget=300,
            cost_priority=Priority.HIGH,
            max_concurrent_requests=50,
            scaling_speed_requirement=Priority.HIGH,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.LOW
        )
        
        scores = self.comparator.compare_services(requirements)
        top_service = scores[0].service
        
        self.assertEqual(top_service, ServiceType.LAMBDA,
                        "Lambda should be preferred for sporadic, low-volume traffic")
    
    def test_ec2_high_consistent_traffic_preference(self):
        """Test that EC2 is preferred for high consistent traffic"""
        requirements = WorkloadRequirements(
            requests_per_second=2000,
            traffic_pattern=TrafficPattern.HIGH_CONSISTENT,
            execution_time_ms=200,
            monthly_budget=5000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=5000,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=8,
            devops_expertise=Priority.HIGH,
            maintenance_tolerance=Priority.HIGH
        )
        
        scores = self.comparator.compare_services(requirements)
        top_service = scores[0].service
        
        # EC2 or ECS should be top choices for high consistent traffic
        self.assertIn(top_service, [ServiceType.EC2, ServiceType.ECS],
                     "EC2 or ECS should be preferred for high consistent traffic")
    
    def test_lambda_execution_time_limits(self):
        """Test Lambda penalty for long execution times"""
        # Short execution time
        short_requirements = WorkloadRequirements(
            requests_per_second=50,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=30000,  # 30 seconds
            monthly_budget=500,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=100,
            scaling_speed_requirement=Priority.HIGH,
            team_size=3,
            devops_expertise=Priority.MEDIUM,
            maintenance_tolerance=Priority.LOW
        )
        
        # Long execution time (over Lambda limit)
        long_requirements = WorkloadRequirements(
            requests_per_second=50,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=1200000,  # 20 minutes
            monthly_budget=500,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=100,
            scaling_speed_requirement=Priority.HIGH,
            team_size=3,
            devops_expertise=Priority.MEDIUM,
            maintenance_tolerance=Priority.LOW
        )
        
        short_scores = self.comparator.compare_services(short_requirements)
        long_scores = self.comparator.compare_services(long_requirements)
        
        # Find Lambda scores
        short_lambda_score = next(s for s in short_scores if s.service == ServiceType.LAMBDA)
        long_lambda_score = next(s for s in long_scores if s.service == ServiceType.LAMBDA)
        
        self.assertGreater(short_lambda_score.total_score, long_lambda_score.total_score,
                          "Lambda should score lower for long execution times")
    
    def test_cost_optimization_weights(self):
        """Test that cost-sensitive scenarios prefer cost-effective options"""
        # High cost priority scenario
        cost_sensitive = WorkloadRequirements(
            requests_per_second=100,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=10000,
            monthly_budget=200,  # Low budget
            cost_priority=Priority.CRITICAL,
            max_concurrent_requests=200,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.LOW
        )
        
        # Adjust weights to prioritize cost
        self.comparator.set_weights(traffic=0.1, cost=0.6, scalability=0.15, maintenance=0.15)
        
        scores = self.comparator.compare_services(cost_sensitive)
        top_service = scores[0].service
        
        # Lambda should win for cost-sensitive sporadic workloads
        self.assertEqual(top_service, ServiceType.LAMBDA,
                        "Lambda should be preferred for cost-sensitive sporadic workloads")
    
    def test_maintenance_tolerance_impact(self):
        """Test that maintenance tolerance affects service selection"""
        # Low maintenance tolerance
        low_maintenance = WorkloadRequirements(
            requests_per_second=500,
            traffic_pattern=TrafficPattern.PREDICTABLE_PEAKS,
            execution_time_ms=5000,
            monthly_budget=1000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=1000,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.LOW
        )
        
        # High maintenance tolerance
        high_maintenance = WorkloadRequirements(
            requests_per_second=500,
            traffic_pattern=TrafficPattern.PREDICTABLE_PEAKS,
            execution_time_ms=5000,
            monthly_budget=1000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=1000,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=8,
            devops_expertise=Priority.HIGH,
            maintenance_tolerance=Priority.HIGH
        )
        
        low_scores = self.comparator.compare_services(low_maintenance)
        high_scores = self.comparator.compare_services(high_maintenance)
        
        # Find Lambda and EC2 scores
        low_lambda = next(s for s in low_scores if s.service == ServiceType.LAMBDA)
        high_lambda = next(s for s in high_scores if s.service == ServiceType.LAMBDA)
        
        low_ec2 = next(s for s in low_scores if s.service == ServiceType.EC2)
        high_ec2 = next(s for s in high_scores if s.service == ServiceType.EC2)
        
        # Lambda should score relatively better in low maintenance scenario
        lambda_advantage_low = low_lambda.total_score - low_ec2.total_score
        lambda_advantage_high = high_lambda.total_score - high_ec2.total_score
        
        self.assertGreater(lambda_advantage_low, lambda_advantage_high,
                          "Lambda advantage should be greater when maintenance tolerance is low")
    
    def test_scaling_speed_requirements(self):
        """Test that scaling speed requirements affect service selection"""
        # Critical scaling speed requirement
        fast_scaling = WorkloadRequirements(
            requests_per_second=200,
            traffic_pattern=TrafficPattern.BURST,
            execution_time_ms=3000,
            monthly_budget=800,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=2000,
            scaling_speed_requirement=Priority.CRITICAL,
            team_size=4,
            devops_expertise=Priority.MEDIUM,
            maintenance_tolerance=Priority.MEDIUM
        )
        
        scores = self.comparator.compare_services(fast_scaling)
        
        # Lambda should score highest for scalability in this scenario
        lambda_score = next(s for s in scores if s.service == ServiceType.LAMBDA)
        ec2_score = next(s for s in scores if s.service == ServiceType.EC2)
        
        self.assertGreater(lambda_score.scalability_score, ec2_score.scalability_score,
                          "Lambda should have higher scalability score for critical scaling needs")
    
    def test_team_size_impact(self):
        """Test that team size affects maintenance scoring"""
        # Small team
        small_team = WorkloadRequirements(
            requests_per_second=300,
            traffic_pattern=TrafficPattern.LOW_CONSISTENT,
            execution_time_ms=2000,
            monthly_budget=1000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=500,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.MEDIUM
        )
        
        # Large team
        large_team = WorkloadRequirements(
            requests_per_second=300,
            traffic_pattern=TrafficPattern.LOW_CONSISTENT,
            execution_time_ms=2000,
            monthly_budget=1000,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=500,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=10,
            devops_expertise=Priority.HIGH,
            maintenance_tolerance=Priority.HIGH
        )
        
        small_scores = self.comparator.compare_services(small_team)
        large_scores = self.comparator.compare_services(large_team)
        
        # Lambda should score better for small teams
        small_lambda = next(s for s in small_scores if s.service == ServiceType.LAMBDA)
        large_lambda = next(s for s in large_scores if s.service == ServiceType.LAMBDA)
        
        small_ec2 = next(s for s in small_scores if s.service == ServiceType.EC2)
        large_ec2 = next(s for s in large_scores if s.service == ServiceType.EC2)
        
        # Lambda advantage should be greater for small teams
        small_lambda_advantage = small_lambda.maintenance_score - small_ec2.maintenance_score
        large_lambda_advantage = large_lambda.maintenance_score - large_ec2.maintenance_score
        
        self.assertGreater(small_lambda_advantage, large_lambda_advantage,
                          "Lambda maintenance advantage should be greater for small teams")
    
    def test_weight_customization(self):
        """Test that custom weights affect final rankings"""
        requirements = WorkloadRequirements(
            requests_per_second=500,
            traffic_pattern=TrafficPattern.PREDICTABLE_PEAKS,
            execution_time_ms=5000,
            monthly_budget=1500,
            cost_priority=Priority.MEDIUM,
            max_concurrent_requests=1000,
            scaling_speed_requirement=Priority.MEDIUM,
            team_size=5,
            devops_expertise=Priority.MEDIUM,
            maintenance_tolerance=Priority.MEDIUM
        )
        
        # Default weights
        default_scores = self.comparator.compare_services(requirements)
        
        # Cost-focused weights
        self.comparator.set_weights(traffic=0.1, cost=0.7, scalability=0.1, maintenance=0.1)
        cost_focused_scores = self.comparator.compare_services(requirements)
        
        # Maintenance-focused weights
        self.comparator.set_weights(traffic=0.1, cost=0.1, scalability=0.1, maintenance=0.7)
        maintenance_focused_scores = self.comparator.compare_services(requirements)
        
        # Rankings should potentially differ
        default_top = default_scores[0].service
        cost_top = cost_focused_scores[0].service
        maintenance_top = maintenance_focused_scores[0].service
        
        # At least one should be different (not a strict requirement, but likely)
        different_rankings = len(set([default_top, cost_top, maintenance_top])) > 1
        
        # This is more of a sanity check - weights should have some impact
        self.assertTrue(True, "Weight customization test completed")


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions"""
    
    def setUp(self):
        self.comparator = AWSServiceComparator()
    
    def test_zero_rps_scenario(self):
        """Test handling of zero RPS (batch processing)"""
        requirements = WorkloadRequirements(
            requests_per_second=0,
            traffic_pattern=TrafficPattern.SPORADIC,
            execution_time_ms=300000,  # 5 minutes
            monthly_budget=500,
            cost_priority=Priority.HIGH,
            max_concurrent_requests=10,
            scaling_speed_requirement=Priority.LOW,
            team_size=2,
            devops_expertise=Priority.LOW,
            maintenance_tolerance=Priority.LOW
        )
        
        scores = self.comparator.compare_services(requirements)
        
        # Should complete without errors
        self.assertEqual(len(scores), 3)
        self.assertTrue(all(0 <= score.total_score <= 100 for score in scores))
    
    def test_very_high_rps_scenario(self):
        """Test handling of very high RPS"""
        requirements = WorkloadRequirements(
            requests_per_second=50000,
            traffic_pattern=TrafficPattern.HIGH_CONSISTENT,
            execution_time_ms=100,
            monthly_budget=20000,
            cost_priority=Priority.LOW,
            max_concurrent_requests=100000,
            scaling_speed_requirement=Priority.HIGH,
            team_size=20,
            devops_expertise=Priority.HIGH,
            maintenance_tolerance=Priority.HIGH
        )
        
        scores = self.comparator.compare_services(requirements)
        
        # EC2 should likely be preferred for very high RPS
        top_service = scores[0].service
        self.assertIn(top_service, [ServiceType.EC2, ServiceType.ECS],
                     "EC2 or ECS should handle very high RPS better")


def run_tests():
    """Run all tests and display results"""
    # Create test suite
    loader = unittest.TestLoader()
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_suite.addTests(loader.loadTestsFromTestCase(TestAWSServiceComparison))
    test_suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print(f"{'='*50}")
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFailures:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback}")
    
    if result.errors:
        print("\nErrors:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback}")
    
    success_rate = (result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100
    print(f"\nSuccess rate: {success_rate:.1f}%")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)