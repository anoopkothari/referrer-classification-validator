"""
CSV Input Handler

Loads referrer data from CSV files.
"""

import pandas as pd
from typing import Dict, List, Any


class CSVInputHandler:
    """Handles loading referrer data from CSV files"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize CSV handler

        Args:
            config: Input configuration
        """
        self.config = config
        self.file_path = config.get('file', '')
        self.columns = config.get('columns', {})
        self.filters = config.get('filters', {})

    def load(self) -> List[Dict[str, Any]]:
        """
        Load referrers from CSV file

        Returns:
            List of referrer dictionaries
        """
        # Load CSV
        df = pd.read_csv(self.file_path)

        # Apply column mapping
        referrer_col = self.columns.get('referrer', 'referrer')
        traffic_col = self.columns.get('traffic', 'traffic')
        users_col = self.columns.get('users', 'users')

        # Apply filters
        min_traffic = self.filters.get('min_traffic', 0)
        if min_traffic > 0 and traffic_col in df.columns:
            df = df[df[traffic_col] >= min_traffic]

        # Convert to list of dicts
        referrers = []
        for _, row in df.iterrows():
            referrer_dict = {
                'referrer': row.get(referrer_col, ''),
                'traffic': {
                    'clicks': row.get(traffic_col, 0),
                    'users': row.get(users_col, 0) if users_col in df.columns else 0
                },
                'metadata': {
                    'source': 'csv',
                    'file': self.file_path
                }
            }
            referrers.append(referrer_dict)

        return referrers
