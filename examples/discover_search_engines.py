#!/usr/bin/env python3
"""
Example: Discover New Search Engines

This example shows how to use the framework to discover new search engines
from Direct traffic using the pre-built search_engines template.

Usage:
    python examples/discover_search_engines.py
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from referrer_validator import ReferrerValidator, load_template


def main():
    print("=" * 80)
    print("EXAMPLE: Search Engine Discovery")
    print("=" * 80)
    print()

    # Load the search_engines template
    print("Loading search_engines template...")
    config = load_template('search_engines')

    # For this example, we'll use a sample CSV file
    # In production, you'd use your actual traffic data
    config['input']['file'] = 'examples/sample_data/direct_traffic_sample.csv'

    print("Template loaded successfully!")
    print()

    # Create validator
    print("Initializing validator...")
    validator = ReferrerValidator(config)
    print()

    # Run validation
    print("Running validation pipeline...")
    print("This may take a few minutes depending on the number of referrers...")
    print()
    results = validator.run()

    # Generate reports
    print()
    output_dir = 'examples/output/search_engines_discovery'
    validator.generate_reports(output_dir)

    print()
    print("=" * 80)
    print("EXAMPLE COMPLETE!")
    print("=" * 80)
    print()
    print(f"Results saved to: {output_dir}/")
    print()
    print("Next steps:")
    print("1. Review summary_report.md")
    print("2. Spot-check top 20 new referrers manually")
    print("3. Update false_positives.yaml if needed")
    print("4. Commit improvements to Git")
    print()


if __name__ == '__main__':
    main()
