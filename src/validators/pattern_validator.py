"""
Pattern Validator

Validates referrers based on URL pattern matching.

Checks:
- Include patterns: Keywords, domain suffixes, URL parameters
- Exclude patterns: Known false positive categories
"""

import re
from typing import Dict, Any, List
from validators.base_validator import BaseValidator


class PatternValidator(BaseValidator):
    """
    Validates referrers based on pattern matching
    """

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)

        # Load patterns
        self.include_patterns = config.get('include_patterns', [])
        self.exclude_patterns = config.get('exclude_patterns', [])

    def validate(self, referrer: str, traffic_data: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate referrer based on pattern matching

        Args:
            referrer: The referrer URL
            traffic_data: Traffic metrics
            metadata: Additional metadata

        Returns:
            Validation result with status, reason, confidence
        """
        referrer_lower = referrer.lower()

        # Check exclude patterns first (higher priority)
        for pattern in self.exclude_patterns:
            if self._matches_pattern(referrer_lower, pattern):
                return {
                    'status': 'FAIL',
                    'reason': f'Matches exclude pattern: {pattern.get("name", "unknown")}',
                    'confidence': 0.9,
                    'details': {'pattern': pattern}
                }

        # Check include patterns
        matched_patterns = []
        for pattern in self.include_patterns:
            if self._matches_pattern(referrer_lower, pattern):
                matched_patterns.append(pattern.get('name', 'unknown'))

        if matched_patterns:
            return {
                'status': 'PASS',
                'reason': f'Matches include patterns: {", ".join(matched_patterns)}',
                'confidence': 0.8,
                'details': {'patterns': matched_patterns}
            }

        # No patterns matched
        return {
            'status': 'WARN',
            'reason': 'No patterns matched',
            'confidence': 0.5,
            'details': {}
        }

    def _matches_pattern(self, referrer: str, pattern: Dict[str, Any]) -> bool:
        """
        Check if referrer matches a pattern

        Args:
            referrer: Referrer URL (lowercased)
            pattern: Pattern definition

        Returns:
            True if matches, False otherwise
        """
        # Keyword matching
        if 'keywords' in pattern:
            for keyword in pattern['keywords']:
                if keyword.lower() in referrer:
                    return True

        # Regex matching
        if 'regex' in pattern:
            if re.search(pattern['regex'], referrer, re.IGNORECASE):
                return True

        # Domain suffix matching
        if 'domain_suffix' in pattern:
            for suffix in pattern['domain_suffix']:
                if referrer.endswith(suffix.lower()):
                    return True

        # URL parameter matching
        if 'url_parameter' in pattern:
            for param in pattern['url_parameter']:
                if f"{param}=" in referrer or f"?{param}" in referrer:
                    return True

        return False
