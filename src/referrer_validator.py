#!/usr/bin/env python3
"""
Referrer Classification Validator - Main Framework

A generic, configurable framework for discovering and validating referrer classifications.

Born from proven methodology:
- Feb 7, 2026: Search engine discovery (25% → 100% accuracy with web search)
- Apr 13, 2026: Reconfirmation (0% → 100% accuracy with web search)

Usage:
    python referrer_validator.py --template search_engines --input data.csv --output results/
    python referrer_validator.py --input config/input.yaml --classification config/classification.yaml --validators config/validators.yaml --output results/
"""

import argparse
import sys
import os
from pathlib import Path
import yaml
import json
from typing import Dict, List, Any

# Import handlers
from input_handlers.csv_handler import CSVInputHandler
from input_handlers.trino_handler import TrinoInputHandler

# Import classifiers
from classifiers.pattern_classifier import PatternClassifier
from classifiers.known_list_classifier import KnownListClassifier

# Import validators
from validators.web_search_validator import WebSearchValidator
from validators.trust_score_validator import TrustScoreValidator
from validators.pattern_validator import PatternValidator

# Import scorers
from scorers.weighted_scorer import WeightedScorer

# Import utils
from utils.config_loader import ConfigLoader
from utils.report_generator import ReportGenerator


class ReferrerValidator:
    """Main framework for referrer classification and validation"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the validator framework

        Args:
            config: Configuration dictionary with input, classification, validators
        """
        self.config = config
        self.input_handler = None
        self.classifiers = []
        self.validators = []
        self.scorer = None
        self.results = []

        self._initialize_components()

    def _initialize_components(self):
        """Initialize all framework components based on config"""

        # Initialize input handler
        input_config = self.config.get('input', {})
        input_type = input_config.get('type', 'csv')

        if input_type == 'csv':
            self.input_handler = CSVInputHandler(input_config)
        elif input_type == 'trino_query':
            self.input_handler = TrinoInputHandler(input_config)
        else:
            raise ValueError(f"Unknown input type: {input_type}")

        # Initialize classifiers
        classification_config = self.config.get('classification', {})
        self.classifiers.append(PatternClassifier(classification_config))
        self.classifiers.append(KnownListClassifier(classification_config))

        # Initialize validators
        validators_config = self.config.get('validators', {})
        for validator_def in validators_config.get('validators', []):
            validator_name = validator_def.get('name')

            if validator_name == 'web_search':
                self.validators.append(WebSearchValidator(validator_def))
            elif validator_name == 'trust_score':
                self.validators.append(TrustScoreValidator(validator_def))
            elif validator_name == 'pattern_match':
                self.validators.append(PatternValidator(validator_def))
            else:
                print(f"Warning: Unknown validator: {validator_name}")

        # Initialize scorer
        self.scorer = WeightedScorer(validators_config)

    def run(self) -> List[Dict[str, Any]]:
        """
        Run the complete classification and validation pipeline

        Returns:
            List of classified and validated referrers
        """
        print("=" * 80)
        print("REFERRER CLASSIFICATION VALIDATOR")
        print("=" * 80)
        print()

        # Step 1: Load input data
        print("Step 1: Loading input data...")
        referrers = self.input_handler.load()
        print(f"  ✓ Loaded {len(referrers)} referrers")
        print()

        # Step 2: Classify referrers
        print("Step 2: Classifying referrers...")
        classified = []
        for referrer in referrers:
            # Try each classifier
            for classifier in self.classifiers:
                result = classifier.classify(referrer)
                if result['matched']:
                    referrer['classification'] = result
                    classified.append(referrer)
                    break

        print(f"  ✓ Classified {len(classified)} referrers")
        print()

        # Step 3: Validate classified referrers
        print("Step 3: Validating referrers...")
        print(f"  Using {len(self.validators)} validators:")
        for validator in self.validators:
            print(f"    - {validator.name} (weight: {validator.weight})")
        print()

        validated = []
        for i, referrer in enumerate(classified, 1):
            if i % 10 == 0:
                print(f"  Processed {i}/{len(classified)} referrers...")

            # Run all validators
            validation_results = []
            for validator in self.validators:
                result = validator.validate(
                    referrer.get('referrer', ''),
                    referrer.get('traffic', {}),
                    referrer.get('metadata', {})
                )
                validation_results.append({
                    'validator': validator.name,
                    'result': result
                })

            # Calculate final score
            final_score = self.scorer.calculate_score(validation_results)

            referrer['validation'] = validation_results
            referrer['final_score'] = final_score
            referrer['status'] = 'PASS' if final_score['pass'] else 'FAIL'

            validated.append(referrer)

        print(f"  ✓ Validated {len(validated)} referrers")
        print()

        self.results = validated
        return validated

    def generate_reports(self, output_dir: str):
        """
        Generate output reports

        Args:
            output_dir: Directory to write reports to
        """
        print("Step 4: Generating reports...")

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        generator = ReportGenerator(self.results, self.config)

        # Generate CSV
        csv_file = output_path / "classified_referrers.csv"
        generator.generate_csv(csv_file)
        print(f"  ✓ CSV: {csv_file}")

        # Generate JSON
        json_file = output_path / "validation_scores.json"
        generator.generate_json(json_file)
        print(f"  ✓ JSON: {json_file}")

        # Generate Markdown summary
        md_file = output_path / "summary_report.md"
        generator.generate_markdown(md_file)
        print(f"  ✓ Summary: {md_file}")

        # Generate new/rejected CSVs
        new_file = output_path / "new_to_add.csv"
        rejected_file = output_path / "rejected_malicious.csv"
        generator.generate_action_csvs(new_file, rejected_file)
        print(f"  ✓ New to add: {new_file}")
        print(f"  ✓ Rejected: {rejected_file}")

        print()
        print("=" * 80)
        print("COMPLETE!")
        print("=" * 80)


def load_template(template_name: str) -> Dict[str, Any]:
    """
    Load a pre-built template configuration

    Args:
        template_name: Name of template (e.g., 'search_engines', 'social_media')

    Returns:
        Combined configuration dictionary
    """
    template_dir = Path(__file__).parent.parent / "templates" / template_name

    if not template_dir.exists():
        raise ValueError(f"Template not found: {template_name}")

    # Load all config files from template
    config = {}

    for config_file in ['input.yaml', 'classification.yaml', 'validators.yaml']:
        file_path = template_dir / config_file
        if file_path.exists():
            with open(file_path, 'r') as f:
                section = yaml.safe_load(f)
                config.update(section)

    return config


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Referrer Classification Validator - Generic framework for referrer discovery and validation'
    )

    # Template mode
    parser.add_argument(
        '--template',
        type=str,
        help='Use pre-built template (e.g., search_engines, social_media, affiliates)'
    )

    # Custom config mode
    parser.add_argument(
        '--input',
        type=str,
        help='Path to input configuration YAML file'
    )
    parser.add_argument(
        '--classification',
        type=str,
        help='Path to classification rules YAML file'
    )
    parser.add_argument(
        '--validators',
        type=str,
        help='Path to validators configuration YAML file'
    )

    # Output
    parser.add_argument(
        '--output',
        type=str,
        required=True,
        help='Output directory for results'
    )

    args = parser.parse_args()

    # Load configuration
    if args.template:
        print(f"Loading template: {args.template}")
        config = load_template(args.template)
    elif args.input and args.classification and args.validators:
        print("Loading custom configuration...")
        config = {}

        with open(args.input, 'r') as f:
            config['input'] = yaml.safe_load(f)

        with open(args.classification, 'r') as f:
            config['classification'] = yaml.safe_load(f)

        with open(args.validators, 'r') as f:
            config['validators'] = yaml.safe_load(f)
    else:
        parser.print_help()
        print("\nError: Must specify either --template OR all of --input, --classification, --validators")
        sys.exit(1)

    # Run validator
    validator = ReferrerValidator(config)
    validator.run()
    validator.generate_reports(args.output)


if __name__ == '__main__':
    main()
