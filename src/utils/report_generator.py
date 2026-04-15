"""
Report Generator Utility

Generates output reports in various formats.
"""

import json
import csv
from typing import Dict, Any, List
from pathlib import Path


class ReportGenerator:
    """Generates output reports from validation results"""

    def __init__(self, results: List[Dict[str, Any]], config: Dict[str, Any]):
        """
        Initialize report generator

        Args:
            results: Validation results
            config: Framework configuration
        """
        self.results = results
        self.config = config

    def generate_csv(self, output_file: str):
        """Generate CSV report"""
        with open(output_file, 'w', newline='') as f:
            if not self.results:
                return

            # Get all keys from first result
            fieldnames = ['referrer', 'status', 'final_score', 'confidence', 'traffic_clicks']

            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for result in self.results:
                row = {
                    'referrer': result.get('referrer', ''),
                    'status': result.get('status', ''),
                    'final_score': result.get('final_score', {}).get('score', 0),
                    'confidence': result.get('final_score', {}).get('confidence', 0),
                    'traffic_clicks': result.get('traffic', {}).get('clicks', 0)
                }
                writer.writerow(row)

    def generate_json(self, output_file: str):
        """Generate JSON report"""
        with open(output_file, 'w') as f:
            json.dump(self.results, f, indent=2)

    def generate_markdown(self, output_file: str):
        """Generate Markdown summary report"""
        passed = [r for r in self.results if r.get('status') == 'PASS']
        failed = [r for r in self.results if r.get('status') == 'FAIL']

        with open(output_file, 'w') as f:
            f.write("# Referrer Classification Summary\n\n")
            f.write(f"**Total Referrers:** {len(self.results)}\n\n")
            f.write(f"**Passed:** {len(passed)}\n")
            f.write(f"**Failed:** {len(failed)}\n\n")

            f.write("## Top 10 Passed Referrers\n\n")
            f.write("| Referrer | Score | Confidence | Clicks |\n")
            f.write("|----------|-------|------------|--------|\n")

            # Sort by traffic
            passed_sorted = sorted(passed, key=lambda x: x.get('traffic', {}).get('clicks', 0), reverse=True)[:10]
            for r in passed_sorted:
                f.write(f"| {r.get('referrer', '')} | ")
                f.write(f"{r.get('final_score', {}).get('score', 0):.2f} | ")
                f.write(f"{r.get('final_score', {}).get('confidence', 0):.2f} | ")
                f.write(f"{r.get('traffic', {}).get('clicks', 0)} |\n")

            f.write("\n## Top 10 Failed Referrers\n\n")
            f.write("| Referrer | Score | Reason | Clicks |\n")
            f.write("|----------|-------|--------|--------|\n")

            failed_sorted = sorted(failed, key=lambda x: x.get('traffic', {}).get('clicks', 0), reverse=True)[:10]
            for r in failed_sorted:
                # Get fail reason from validation results
                reason = "Unknown"
                for v in r.get('validation', []):
                    if v.get('result', {}).get('status') == 'FAIL':
                        reason = v.get('result', {}).get('reason', 'Unknown')
                        break

                f.write(f"| {r.get('referrer', '')} | ")
                f.write(f"{r.get('final_score', {}).get('score', 0):.2f} | ")
                f.write(f"{reason} | ")
                f.write(f"{r.get('traffic', {}).get('clicks', 0)} |\n")

    def generate_action_csvs(self, new_file: str, rejected_file: str):
        """Generate action-specific CSV files"""
        # New to add (passed validation)
        passed = [r for r in self.results if r.get('status') == 'PASS']
        if passed:
            with open(new_file, 'w', newline='') as f:
                fieldnames = ['referrer', 'score', 'confidence', 'clicks']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()

                for r in passed:
                    writer.writerow({
                        'referrer': r.get('referrer', ''),
                        'score': r.get('final_score', {}).get('score', 0),
                        'confidence': r.get('final_score', {}).get('confidence', 0),
                        'clicks': r.get('traffic', {}).get('clicks', 0)
                    })

        # Rejected (failed validation)
        failed = [r for r in self.results if r.get('status') == 'FAIL']
        if failed:
            with open(rejected_file, 'w', newline='') as f:
                fieldnames = ['referrer', 'reason', 'clicks']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()

                for r in failed:
                    # Get fail reason
                    reason = "Unknown"
                    for v in r.get('validation', []):
                        if v.get('result', {}).get('status') == 'FAIL':
                            reason = v.get('result', {}).get('reason', 'Unknown')
                            break

                    writer.writerow({
                        'referrer': r.get('referrer', ''),
                        'reason': reason,
                        'clicks': r.get('traffic', {}).get('clicks', 0)
                    })
