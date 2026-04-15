"""
Weighted Scorer

Calculates final scores based on weighted validator results.
"""

from typing import Dict, Any, List


class WeightedScorer:
    """Calculates weighted scores from validator results"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize weighted scorer

        Args:
            config: Scoring configuration
        """
        self.config = config
        self.scoring_config = config.get('scoring', {})
        self.pass_threshold = self.scoring_config.get('pass_threshold', 0.7)
        self.confidence_threshold = self.scoring_config.get('confidence_threshold', 0.8)

    def calculate_score(self, validation_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Calculate weighted final score

        Args:
            validation_results: List of validator results

        Returns:
            Final score dictionary with pass/fail, score, confidence
        """
        total_weight = 0
        weighted_score = 0
        min_confidence = 1.0

        for validation in validation_results:
            validator_name = validation.get('validator', '')
            result = validation.get('result', {})

            # Get validator weight from config
            weight = self._get_validator_weight(validator_name)

            # Get validator status and confidence
            status = result.get('status', 'FAIL')
            confidence = result.get('confidence', 0.5)

            # Convert status to numeric score
            if status == 'PASS':
                score = 1.0
            elif status == 'WARN':
                score = 0.5
            else:  # FAIL
                score = 0.0

            # Add to weighted score
            weighted_score += score * weight
            total_weight += weight

            # Track minimum confidence
            min_confidence = min(min_confidence, confidence)

        # Calculate final score
        if total_weight > 0:
            final_score = weighted_score / total_weight
        else:
            final_score = 0.0

        # Determine pass/fail
        passed = final_score >= self.pass_threshold and min_confidence >= self.confidence_threshold

        return {
            'score': final_score,
            'pass': passed,
            'confidence': min_confidence,
            'threshold': self.pass_threshold,
            'details': {
                'weighted_score': weighted_score,
                'total_weight': total_weight,
                'min_confidence': min_confidence
            }
        }

    def _get_validator_weight(self, validator_name: str) -> float:
        """Get weight for a specific validator"""
        validators = self.config.get('validators', [])
        for v in validators:
            if v.get('name') == validator_name:
                return v.get('weight', 0.1)
        return 0.1
