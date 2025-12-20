# Contributing to WiFi Brute Force Tool

First off, thank you for considering contributing to WiFi Brute Force Tool! It's people like you that make this tool better for everyone.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Pull Request Process](#pull-request-process)
- [Security Considerations](#security-considerations)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in all interactions.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards others

**Unacceptable behavior includes:**
- Harassment, trolling, or derogatory comments
- Publishing others' private information
- Any illegal or unethical activities
- Promoting misuse of security tools

---

## How Can I Contribute?

### Reporting Bugs

Before submitting a bug report:
1. Check the [existing issues](https://github.com/mmoobbeeiidat-design/wifi-brute-tool/issues)
2. Ensure you're using the latest version
3. Gather relevant information (OS version, Python version, error messages)

**When submitting a bug report, include:**
- Clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Error messages and stack traces
- System information

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:
1. Check existing feature requests
2. Provide clear use case
3. Explain why it would be useful
4. Consider implementation complexity

### Contributing Code

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Make your changes**
4. **Test thoroughly**
5. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
6. **Push to your branch** (`git push origin feature/AmazingFeature`)
7. **Open a Pull Request**

---

## Development Setup

### Prerequisites

- Python 3.7 or higher
- Git
- Windows 10/11 (for testing WiFi functionality)

### Setup Instructions

```bash
# 1. Fork and clone the repository
git clone https://github.com/mmoobbeeiidat-design/wifi-brute-tool.git
cd wifi-brute-tool

# 2. Create a virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# 4. Install development dependencies
pip install -r requirements-dev.txt

# 5. Install package in editable mode
pip install -e .

# 6. Verify installation
wifi-brute --version
```

---

## Coding Standards

### Python Style Guide

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) with some modifications:

- **Line length**: 100 characters (not 79)
- **Imports**: Organized using `isort`
- **Formatting**: Automated with `black`
- **Type hints**: Encouraged but not required
- **Docstrings**: Required for all public functions/classes (Google style)

### Code Formatting

```bash
# Format code with black
black wifi_brute_tool/

# Sort imports
isort wifi_brute_tool/

# Check style
flake8 wifi_brute_tool/

# Type checking
mypy wifi_brute_tool/

# Linting
pylint wifi_brute_tool/
```

### Documentation Style

Use Google-style docstrings:

```python
def example_function(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Longer description if needed, explaining what the function does,
    its purpose, and any important details.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
        
    Returns:
        bool: Description of return value
        
    Raises:
        ValueError: When param2 is negative
        
    Example:
        >>> example_function("test", 5)
        True
    """
    if param2 < 0:
        raise ValueError("param2 must be non-negative")
    return len(param1) > param2
```

### Commit Messages

Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
type(scope): subject

body

footer
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(scanner): add support for 5GHz networks

fix(brute_forcer): handle connection timeout correctly

docs(readme): update installation instructions
```

---

## Testing Guidelines

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=wifi_brute_tool --cov-report=html

# Run specific test file
pytest tests/test_scanner.py

# Run with verbose output
pytest -v
```

### Writing Tests

- Place tests in the `tests/` directory
- Name test files `test_*.py`
- Name test functions `test_*`
- Use descriptive test names
- Include docstrings explaining what is tested
- Aim for high code coverage (>80%)

**Example test:**

```python
def test_password_generator_numeric():
    """Test that numeric password generator creates valid passwords."""
    generator = PasswordGenerator()
    passwords = generator.generate_numeric(min_length=4, max_length=6, max_count=10)
    
    assert len(passwords) == 10
    for pwd in passwords:
        assert pwd.isdigit()
        assert 4 <= len(pwd) <= 6
```

---

## Pull Request Process

### Before Submitting

1. **Update documentation** - Reflect any API changes in README.md
2. **Add tests** - All new features should have tests
3. **Run tests** - Ensure all tests pass
4. **Format code** - Run black and isort
5. **Check style** - Run flake8 and pylint
6. **Update CHANGELOG** - Add entry for your changes

### PR Checklist

- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] Commit messages follow conventions
- [ ] No merge conflicts
- [ ] PR description clearly explains changes

### Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, PR will be merged
4. Your contribution will be credited

---

## Security Considerations

### Responsible Development

When contributing to this security tool:

1. **Never commit sensitive data** (passwords, network names, etc.)
2. **Consider ethical implications** of new features
3. **Add appropriate warnings** for dangerous operations
4. **Follow security best practices** in code
5. **Document security considerations** in comments

### Reporting Security Issues

**DO NOT** open public issues for security vulnerabilities.

Instead:
1. Email: github.poppy814@passinbox.com
2. Provide detailed description
3. Include steps to reproduce
4. Wait for response before public disclosure

---

## Questions?

- **General questions**: Open a [GitHub Discussion](https://github.com/mmoobbeeiidat-design/wifi-brute-tool/discussions)
- **Bug reports**: Open an [Issue](https://github.com/mmoobbeeiidat-design/wifi-brute-tool/issues)
- **Security concerns**: Email github.poppy814@passinbox.com
- **Direct contact**: github.poppy814@passinbox.com

---

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to WiFi Brute Force Tool! 🎉

---

**Remember**: This tool is for educational and authorized testing only. Contributions should maintain the project's ethical standards.
