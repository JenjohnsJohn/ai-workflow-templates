# ai-workflow-templates

Build a review queue from model scores and a finite budget.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `plan([("a",0.9), ("b",0.3)], 1)` to queue b for review and keep a as a draft. The synthetic baseline uses one review slot and zero API calls. Lower the budget to zero to see the deferred path.

## Limitations

Scores are illustrative and require calibration. Every output remains a draft or review item. No automatic publication or external execution.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
