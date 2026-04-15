"""
Pattern Classifier

Classifies referrers based on pattern matching (keywords, regex, etc.)
"""

import re
from typing import Dict, Any


class PatternClassifier:
    """Classifies referrers using pattern matching"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize pattern classifier

        Args:
            config: Classification configuration
        """
        self.config = config
        self.category = config.get('category', {})
        self.include_patterns = self.category.get('include_patterns', [])
        self.exclude_patterns = self.category.get('exclude_patterns', [])

    def classify(self, referrer_dict: Dict[str, Any]) -> Dict[str, Any]:
        """
        Classify a referrer

        Args:
            referrer_dict: Referrer data

        Returns:
            Classification result with matched=True/False
        """
        referrer = referrer_dict.get('referrer', '').lower()

        # Check exclude patterns first (higher priority)
        for pattern in self.exclude_patterns:
            if self._matches_pattern(referrer, pattern):
                return {
                    'matched': False,
                    'reason': 'Matches exclude pattern',
                    'category': 'excluded',
                    'pattern': pattern.get('name', 'unknown')
                }

        # Check include patterns
        for pattern in self.include_patterns:
            if self._matches_pattern(referrer, pattern):
                return {
                    'matched': True,
                    'reason': 'Matches include pattern',
                    'category': self.category.get('name', 'unknown'),
                    'pattern': pattern.get('name', 'unknown')
                }

        # No match
        return {
            'matched': False,
            'reason': 'No patterns matched',
            'category': 'unknown'
        }

    def _matches_pattern(self, referrer: str, pattern: Dict[str, Any]) -> bool:
        """Check if referrer matches a pattern"""
        # Keyword matching
        if 'keywords' in pattern:
            for keyword in pattern['keywords']:
                if keyword.lower() in referrer:
                    return True

        # Regex matching
        if 'regex' in pattern:
            if re.search(pattern['regex'], referrer, re.IGNORECASE):
                return True

        # Pattern list matching
        if 'patterns' in pattern:
            for p in pattern['patterns']:
                if re.search(p, referrer, re.IGNORECASE):
                    return True

        return False
