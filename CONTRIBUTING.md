# Contributing to SCM-Cert-Bench

Thank you for your interest in contributing to SCM-Cert-Bench! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Issues

- Use GitHub Issues to report bugs or suggest features
- Provide clear descriptions and reproducible examples
- Include relevant logs and error messages

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`pytest`)
5. Run linters (`ruff check . && black --check .`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/scm-cert-bench.git
cd scm-cert-bench

# Run setup script
./scripts/setup.sh

# Activate environment
source venv/bin/activate

# Install development dependencies
pip install -r requirements.txt
```

### Code Style

- Follow PEP 8 style guidelines
- Use Black for code formatting (`black .`)
- Use Ruff for linting (`ruff check .`)
- Add type hints where appropriate
- Write docstrings for all public functions/classes

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high test coverage

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=generation --cov=evaluation
```

### Adding New Cognitive Templates

1. Define template in `generation/templates/`
2. Add template validation rules in `generation/shacl/`
3. Update template distribution in `config.py`
4. Add tests for the new template
5. Document the template in generation README

### Improving the Benchmark

Contributions to improve the benchmark are welcome:

- Adding more diverse question types
- Expanding the knowledge base
- Improving adversarial variants
- Enhancing evaluation metrics

### Documentation

- Update relevant README files
- Add docstrings to new code
- Update the main README if adding major features
- Consider adding examples

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the work, not the person
- Help maintain a welcoming community

## Questions?

Open an issue or discussion on GitHub if you have questions about contributing.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
