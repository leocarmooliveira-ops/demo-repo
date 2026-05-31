# demo-repo

A small Python utility for converting temperatures between Celsius, Fahrenheit, and Kelvin.

## Usage

```python
from converter import to_celsius, to_fahrenheit, to_kelvin

print(to_celsius(212, "fahrenheit"))   # 100.0
print(to_fahrenheit(100, "celsius"))   # 212.0
print(to_kelvin(0, "celsius"))         # 273.15
```

## Running tests

```bash
python -m pytest tests/
```
