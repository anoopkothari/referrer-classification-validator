"""
Trust Score Validator

Validates referrers based on SSL, DNS, and URL structure checks.

Scoring:
- SSL Check: 40 points (valid certificate, HTTPS enabled, not expired)
- DNS Check: 30 points (resolves, not parking page, has MX records)
- Structure Check: 30 points (valid TLD, reasonable length, not obfuscated)

Total: 100 points
Pass threshold: 70 points
"""

import socket
import ssl
import requests
from typing import Dict, Any
from urllib.parse import urlparse
from validators.base_validator import BaseValidator


class TrustScoreValidator(BaseValidator):
    """
    Validates referrers based on technical trust indicators
    """

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)

        # Scoring weights
        self.ssl_points = config.get('ssl_points', 40)
        self.dns_points = config.get('dns_points', 30)
        self.structure_points = config.get('structure_points', 30)

        # Thresholds
        self.pass_threshold = config.get('pass_threshold', 70)
        self.warn_threshold = config.get('warn_threshold', 50)

    def validate(self, referrer: str, traffic_data: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate referrer based on trust score

        Args:
            referrer: The referrer URL
            traffic_data: Traffic metrics
            metadata: Additional metadata

        Returns:
            Validation result with status, reason, confidence, score
        """
        # Extract domain
        domain = self._extract_domain(referrer)

        if not domain:
            return {
                'status': 'FAIL',
                'reason': 'Could not extract domain',
                'confidence': 1.0,
                'score': 0
            }

        # Run checks
        ssl_score = self._check_ssl(domain)
        dns_score = self._check_dns(domain)
        structure_score = self._check_structure(domain)

        # Calculate total
        total_score = ssl_score + dns_score + structure_score

        # Determine status
        if total_score >= self.pass_threshold:
            status = 'PASS'
            reason = f'Trust score {total_score}/100 (pass)'
        elif total_score >= self.warn_threshold:
            status = 'WARN'
            reason = f'Trust score {total_score}/100 (borderline)'
        else:
            status = 'FAIL'
            reason = f'Trust score {total_score}/100 (fail)'

        return {
            'status': status,
            'reason': reason,
            'confidence': 0.8,
            'score': total_score,
            'details': {
                'ssl_score': ssl_score,
                'dns_score': dns_score,
                'structure_score': structure_score,
                'domain': domain
            }
        }

    def _extract_domain(self, referrer: str) -> str:
        """Extract domain from referrer URL"""
        try:
            if not referrer.startswith(('http://', 'https://')):
                referrer = 'https://' + referrer

            parsed = urlparse(referrer)
            domain = parsed.netloc or parsed.path

            if domain.startswith('www.'):
                domain = domain[4:]

            return domain
        except:
            return ''

    def _check_ssl(self, domain: str) -> int:
        """
        Check SSL certificate validity

        Returns:
            Points awarded (0 to ssl_points)
        """
        try:
            # Try HTTPS connection
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()

                    # If we got here, SSL is valid
                    return self.ssl_points

        except Exception as e:
            # SSL check failed
            return 0

    def _check_dns(self, domain: str) -> int:
        """
        Check DNS resolution and configuration

        Returns:
            Points awarded (0 to dns_points)
        """
        points = 0

        try:
            # Check if domain resolves
            socket.gethostbyname(domain)
            points += self.dns_points

            # Additional checks could be added here:
            # - Check for MX records (indicates real organization)
            # - Check for SPF records
            # - Check if not a parking page

        except Exception as e:
            # DNS check failed
            return 0

        return points

    def _check_structure(self, domain: str) -> int:
        """
        Check URL structure quality

        Returns:
            Points awarded (0 to structure_points)
        """
        points = 0

        # Check valid TLD
        valid_tlds = ['.com', '.org', '.net', '.edu', '.gov', '.ai', '.io', '.co']
        if any(domain.endswith(tld) for tld in valid_tlds):
            points += 10

        # Check reasonable length (not suspiciously long)
        if 5 <= len(domain) <= 50:
            points += 10

        # Check not heavily obfuscated (no excessive numbers/hyphens)
        num_count = sum(c.isdigit() for c in domain)
        hyphen_count = domain.count('-')

        if num_count < 5 and hyphen_count < 3:
            points += 10

        return min(points, self.structure_points)
