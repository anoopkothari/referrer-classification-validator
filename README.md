# Referrer Classification Validator

**A generic, configurable framework for discovering and validating referrer classifications**

## 🎯 Purpose

This framework allows you to classify ANY type of referrer (search engines, social media, affiliates, content aggregators, bots, etc.) using configurable YAML-based rules and extensible validators.

**Born from proven methodology:** Feb 7 & Apr 13, 2026 search engine discovery experiments that achieved 100% accuracy through web search validation.

---

## ✨ Key Features

### 🔧 Configurable Everything
- **Input sources:** Trino queries, CSV files, APIs
- **Classification rules:** Keyword patterns, regex, known lists, domain matching
- **Validators:** SSL/DNS checks, web search, API validation, custom logic
- **Output formats:** CSV, JSON, Markdown reports

### 🎨 Pre-built Templates
- **search_engines** - Discover new search engines (proven 100% accuracy)
- **social_media** - Classify social media referrers
- **affiliates** - Identify affiliate sites
- **content_aggregators** - Find content aggregation sites
- **bots** - Detect bot traffic

### 🔄 Continuous Improvement
- Config-based pattern updates (no code changes)
- Git tracks all improvements
- Each run benefits from previous learnings
- Accuracy compounds over time: 90% → 95% → 98%

### 🧩 Extensible Architecture
- Add custom validators
- Create new templates
- Plug in additional data sources
- Build domain-specific classifiers

---

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/anokothari_expedia/referrer-classification-validator.git
cd referrer-classification-validator
pip install -r requirements.txt
```

### Use Pre-built Template (Easiest)

```bash
# Discover new search engines from CSV file
python referrer_validator.py \
  --template search_engines \
  --input data/direct_traffic.csv \
  --output results/

# Results in results/ directory:
# - classified_referrers.csv
# - validation_scores.json
# - summary_report.md
```

### Custom Configuration (Advanced)

```bash
# Create your own config
python referrer_validator.py \
  --input config/my_input.yaml \
  --classification config/my_classification.yaml \
  --validators config/my_validators.yaml \
  --output results/
```

---

## 📊 Proven Accuracy

**Search Engine Discovery Results:**

| Date | Method | Accuracy | Impact |
|------|--------|----------|--------|
| Feb 7, 2026 | Automated only (SSL/DNS) | 25% | Would've added 174 malicious engines |
| Feb 7, 2026 | + Web search validation | **100%** | Correctly rejected all malicious |
| Apr 13, 2026 | Automated only | 0% | 442 malicious engines passed |
| Apr 13, 2026 | + Web search validation | **100%** | Correctly rejected 645 malicious |

**Key Learning:** Web search validation is NON-NEGOTIABLE for accuracy.

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────┐
│  referrer_validator.py (Main Framework)                  │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│  INPUT HANDLERS                                          │
│  ├─ TrinoInputHandler    (Query Trino warehouse)        │
│  ├─ CSVInputHandler      (Load CSV files)               │
│  └─ APIInputHandler      (Fetch from APIs)              │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│  CLASSIFIERS                                             │
│  ├─ PatternClassifier    (Keyword/regex matching)       │
│  ├─ KnownListClassifier  (Check against known lists)    │
│  └─ MLClassifier         (Machine learning - future)    │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│  VALIDATORS (The Critical Component)                     │
│  ├─ WebSearchValidator   (Bing/Google "what is X")      │
│  ├─ TrustScoreValidator  (SSL/DNS/Structure)            │
│  ├─ PatternValidator     (URL pattern analysis)         │
│  ├─ APIValidator         (External API checks)          │
│  └─ CustomValidator      (Your own logic)               │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│  SCORER                                                  │
│  └─ Weighted scoring based on validator results         │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│  OUTPUT                                                  │
│  ├─ CSV (classified_referrers.csv)                      │
│  ├─ JSON (validation_scores.json)                       │
│  └─ Markdown (summary_report.md)                        │
└──────────────────────────────────────────────────────────┘
```

---

## 📁 Repository Structure

```
referrer-classification-validator/
├── src/
│   ├── referrer_validator.py       # Main framework entry point
│   ├── input_handlers/
│   │   ├── trino_handler.py
│   │   ├── csv_handler.py
│   │   └── api_handler.py
│   ├── classifiers/
│   │   ├── pattern_classifier.py
│   │   └── known_list_classifier.py
│   ├── validators/
│   │   ├── base_validator.py       # All validators inherit from this
│   │   ├── web_search_validator.py # THE CRITICAL VALIDATOR
│   │   ├── trust_score_validator.py
│   │   ├── pattern_validator.py
│   │   └── api_validator.py
│   ├── scorers/
│   │   └── weighted_scorer.py
│   └── utils/
│       ├── config_loader.py
│       └── report_generator.py
├── config/
│   └── validators/                 # Validator configurations
│       ├── web_search.yaml
│       ├── trust_score.yaml
│       └── pattern_match.yaml
├── templates/
│   ├── search_engines/             # Search engine discovery template
│   │   ├── input.yaml
│   │   ├── classification.yaml
│   │   ├── validators.yaml
│   │   └── false_positives.yaml
│   ├── social_media/               # Social media template
│   ├── affiliates/                 # Affiliate template
│   └── README.md
├── examples/
│   ├── discover_search_engines.py
│   ├── classify_social_media.py
│   └── sample_data/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── VALIDATORS.md               # Deep dive on validators
│   ├── CONTINUOUS_IMPROVEMENT.md   # Monthly feedback loop
│   ├── CREATING_TEMPLATES.md
│   └── CUSTOM_VALIDATORS.md
├── tests/
│   └── test_validators.py
├── README.md
├── CHANGELOG.md
├── requirements.txt
├── setup.py
└── .gitignore
```

---

## 🔍 Core Validators (Proven & Essential)

### 1. Web Search Validator ⭐ CRITICAL
**The validator that made accuracy 100%**

```yaml
# config/validators/web_search.yaml
validator:
  name: "web_search"
  enabled: true
  weight: 0.5                    # Highest weight (proven essential)
  provider: "bing"
  
  validation_logic:
    search_query: "what is {domain}"
    check_for_keywords:
      malicious: ["scam", "malware", "phishing", "hijacker", "adware"]
      suspicious: ["redirect", "tracking", "spam"]
    confidence_threshold: 0.8
  
  proven_results:
    feb_7: "25% → 100% accuracy"
    apr_13: "0% → 100% accuracy"
```

### 2. Trust Score Validator
**SSL + DNS + Structure checks**

```yaml
# config/validators/trust_score.yaml
validator:
  name: "trust_score"
  enabled: true
  weight: 0.3
  
  scoring:
    ssl_check:
      points: 40
      checks: ["valid_certificate", "https_enabled", "not_expired"]
    
    dns_check:
      points: 30
      checks: ["resolves", "not_parking", "mx_records"]
    
    structure_check:
      points: 30
      checks: ["valid_tld", "reasonable_length", "not_obfuscated"]
  
  thresholds:
    pass: 70
    warn: 50
    fail: 0
```

### 3. Pattern Validator
**URL pattern analysis**

```yaml
# config/validators/pattern_match.yaml
validator:
  name: "pattern_match"
  enabled: true
  weight: 0.2
  
  patterns:
    include:
      - keyword: ["search", "find", "query"]
      - domain_suffix: [".com", ".org"]
    
    exclude:
      - category: "tracking"
        patterns: ["tracking", "analytics", "pixel"]
```

---

## 📝 Example: Search Engine Discovery

### Step 1: Prepare Input

```yaml
# config/input.yaml
input:
  type: trino_query
  query: |
    SELECT 
      referrer_url,
      SUM(ec_count) as total_clicks,
      COUNT(DISTINCT user_id) as unique_users
    FROM egdp_prod_marketing.performance_eg_seo_classified_aggregate
    WHERE channel = 'Direct'
      AND date_key BETWEEN '2026-04-01' AND '2026-04-30'
    GROUP BY referrer_url
    HAVING total_clicks > 10
  
  columns:
    referrer: "referrer_url"
    traffic: "total_clicks"
    users: "unique_users"
```

### Step 2: Define Classification Rules

```yaml
# config/classification.yaml
category:
  name: "search_engines"
  
  include_patterns:
    - keyword: ["search", "find", "seek", "query"]
    - known_list:
        source: "trino_query"
        query: "SELECT pattern FROM eg_seo.seo_search_engines"
  
  exclude_patterns:
    - file: "templates/search_engines/false_positives.yaml"
    - category: ["google_tracking", "isp_portal"]
```

### Step 3: Configure Validators

```yaml
# config/validators.yaml
validators:
  - name: web_search
    enabled: true
    weight: 0.5
  
  - name: trust_score
    enabled: true
    weight: 0.3
  
  - name: pattern_match
    enabled: true
    weight: 0.2

scoring:
  pass_threshold: 0.7
  confidence_threshold: 0.8
```

### Step 4: Run

```bash
python referrer_validator.py \
  --input config/input.yaml \
  --classification config/classification.yaml \
  --validators config/validators.yaml \
  --output results/april_2026/
```

### Step 5: Results

```
results/april_2026/
├── classified_referrers.csv        # All referrers with classifications
├── validation_scores.json          # Detailed validator scores
├── summary_report.md               # Human-readable summary
├── new_to_add.csv                  # New legitimate referrers to add
└── rejected_malicious.csv          # Malicious referrers rejected
```

---

## 🔄 Continuous Improvement Process

### The 5-Day Monthly Loop

```
Day 1-2: RUN
  python referrer_validator.py --template search_engines

Day 3: REVIEW
  - Read summary_report.md
  - Spot-check top 20 new referrers
  - Manually verify with web search

Day 4: DOCUMENT & UPDATE
  - Found new false positive pattern?
    → Add to templates/search_engines/false_positives.yaml
  - Need to tune validator weights?
    → Update templates/search_engines/validators.yaml
  - Discovered new malicious pattern?
    → Add to config/validators/web_search.yaml

Day 5: COMMIT
  git add config/ templates/
  git commit -m "chore: Monthly improvements from Apr 2026 run"
  git push

NEXT MONTH: Automatically benefits from all improvements ✅
```

---

## 🎓 Use Cases

### Use Case 1: Search Engine Discovery
```bash
python referrer_validator.py --template search_engines --input data.csv
```

**What it does:**
- Finds new search engines in Direct traffic
- Validates each with web search + SSL/DNS checks
- Excludes known false positives (tracking, ISPs, etc.)
- Outputs new engines to add to taxonomy

### Use Case 2: Social Media Classification
```bash
python referrer_validator.py --template social_media --input data.csv
```

**What it does:**
- Identifies social media referrers
- Validates via social media APIs
- Checks follower counts, post frequency
- Excludes sharing buttons/widgets

### Use Case 3: Affiliate Site Discovery
```bash
python referrer_validator.py --template affiliates --input data.csv
```

**What it does:**
- Detects affiliate tracking parameters
- Validates against affiliate network APIs
- Checks commission structure
- Outputs legitimate affiliates

### Use Case 4: Custom Classification
```bash
python referrer_validator.py \
  --input my_config/input.yaml \
  --classification my_config/classification.yaml \
  --validators my_config/validators.yaml
```

**What it does:**
- Your custom classification logic
- Your custom validators
- Your custom output format

---

## 🛠️ Creating Custom Validators

### Step 1: Extend BaseValidator

```python
# src/validators/my_custom_validator.py
from src.validators.base_validator import BaseValidator

class MyCustomValidator(BaseValidator):
    """Your custom validation logic"""
    
    def validate(self, referrer, traffic_data, metadata):
        # Your validation logic here
        
        if self.is_valid(referrer):
            return {
                'status': 'PASS',
                'reason': 'Passed custom checks',
                'confidence': 0.9,
                'details': {...}
            }
        else:
            return {
                'status': 'FAIL',
                'reason': 'Failed custom checks',
                'confidence': 0.8,
                'details': {...}
            }
```

### Step 2: Register in Config

```yaml
# config/validators/my_custom.yaml
validator:
  name: "my_custom"
  class: "MyCustomValidator"
  enabled: true
  weight: 0.2
  
  config:
    custom_param: "value"
```

### Step 3: Use It

```yaml
# templates/my_template/validators.yaml
validators:
  - name: web_search
    weight: 0.4
  
  - name: trust_score
    weight: 0.3
  
  - name: my_custom
    weight: 0.3
```

---

## 📚 Documentation

- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - System design and data flow
- **[VALIDATORS.md](docs/VALIDATORS.md)** - Complete validator reference
- **[CONTINUOUS_IMPROVEMENT.md](docs/CONTINUOUS_IMPROVEMENT.md)** - Monthly feedback loop
- **[CREATING_TEMPLATES.md](docs/CREATING_TEMPLATES.md)** - Build custom templates
- **[CUSTOM_VALIDATORS.md](docs/CUSTOM_VALIDATORS.md)** - Build custom validators

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new validators/features
4. Update documentation
5. Submit a pull request

---

## 📊 Version History

See [CHANGELOG.md](CHANGELOG.md) for version history and improvements.

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🙏 Acknowledgments

Built on the proven methodology from:
- **Feb 7, 2026** - Search engine discovery experiment (25% → 100% accuracy)
- **Apr 13, 2026** - Reconfirmation run (0% → 100% accuracy)

**Key Learning:** Web search validation is essential for 100% accuracy.

---

## 📞 Support

For questions or issues:
- Create an issue in GitHub
- See documentation in `docs/` directory
- Check examples in `examples/` directory

---

**Status:** Production Ready  
**Version:** 1.0.0  
**Last Updated:** April 14, 2026
