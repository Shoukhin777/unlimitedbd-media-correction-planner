# UnlimitedBD Media Correction Planner

Created and owned by Shoukhin.

Merge overlapping quality findings into bounded revision windows and propose conservative corrective actions with mandatory re-review.

## Quick start

Python 3.10+; no third-party Python packages.

~~~sh
python tool.py example.json
python -m unittest -v
~~~

See [example.json](example.json) for the synthetic input schema and configurable thresholds. Exit code 0 means the input was processed, not that a release has been approved. Exit code 2 means invalid input or analysis unavailable.

## Scope and limitations

Produces a non-executing correction plan. No automatic edit, replacement, deletion, approval or publish; findings and timestamps must be reviewed.

JSON input only. No editing or external services.

This is an original standalone community implementation. It contains no production credentials, private deployment data or third-party media. Synthetic fixture generation is included where applicable. Local tests do not certify live production, subjective media quality or external services.

## Search topics

#VideoCorrection #QualityControl #Timeline #ProductionPlanning #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
