# RAG Source Ablation Lab

Measures how much judged claim coverage depends on each retrieved source.

This is an offline Python 3.11+ portfolio demo. Inputs used by the demo and tests are synthetic; no services, credentials or third-party Python packages are needed.

## Run the demo and tests

```sh
python lab.py
python -m unittest -v
```

## Example

The demo calls:

```python
ablation(["price", "term", "eligibility"], {"policy": ["price", "term"], "faq": ["price"]})
```

Output:

```json
{
  "coverage": 0.6666666666666666,
  "without_source": {
    "faq": {
      "coverage": 0.6666666666666666,
      "lost_claims": []
    },
    "policy": {
      "coverage": 0.3333333333333333,
      "lost_claims": [
        "term"
      ]
    }
  }
}
```

## Scope and limitations

Uses supplied evidence labels, not model-generated judgments. It does not measure answer correctness or causal effects of removing text from a model prompt.
