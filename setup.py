"""
Setup script for WiFi Brute Force Tool.

This script allows the package to be installed using pip.
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_file(filename):
    """Read content from a file."""
    here = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(here, filename), encoding='utf-8') as f:
        return f.read()

# Read version from __init__.py
def get_version():
    """Extract version from package __init__.py"""
    here = os.path.abspath(os.path.dirname(__file__))
    init_path = os.path.join(here, 'wifi_brute_tool', '__init__.py')
    with open(init_path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('__version__'):
                return line.split('=')[1].strip().strip('"').strip("'")
    return '1.0.0'

setup(
    name='wifi-brute-tool',
    version=get_version(),
    
    # Package information
    description='A professional Wi-Fi password security testing tool',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    
    # Author information
    author='Mohammad Obeidat',
    author_email='github.poppy814@passinbox.com',
    
    # Project URLs
    url='https://github.com/mmoobbeeiidat-design/wifi-brute-tool',
    project_urls={
        'Bug Reports': 'https://github.com/mmoobbeeiidat-design/wifi-brute-tool/issues',
        'Source': 'https://github.com/mmoobbeeiidat-design/wifi-brute-tool',
        'Documentation': 'https://github.com/mmoobbeeiidat-design/wifi-brute-tool#readme',
    },
    
    # License
    license='MIT',
    
    # Package configuration
    packages=find_packages(exclude=['tests', 'tests.*', 'docs', 'examples']),
    include_package_data=True,
    
    # Python version requirement
    python_requires='>=3.7',
    
    # Dependencies
    install_requires=[
        # No external dependencies - uses only Python standard library
    ],
    
    # Optional dependencies for development
    extras_require={
        'dev': [
            'pytest>=7.0.0',
            'pytest-cov>=4.0.0',
            'black>=22.0.0',
            'flake8>=5.0.0',
            'mypy>=0.990',
        ],
        'docs': [
            'sphinx>=5.0.0',
            'sphinx-rtd-theme>=1.0.0',
        ],
    },
    
    # Entry points for command-line scripts
    entry_points={
        'console_scripts': [
            'wifi-brute=wifi_brute_tool.cli:main',
            'wifi-brute-tool=wifi_brute_tool.cli:main',
        ],
    },
    
    # Package classifiers
    classifiers=[
        # Development status
        'Development Status :: 4 - Beta',
        
        # Intended audience
        'Intended Audience :: Information Technology',
        'Intended Audience :: System Administrators',
        'Intended Audience :: Education',
        
        # Topic
        'Topic :: Security',
        'Topic :: System :: Networking',
        'Topic :: Education :: Testing',
        
        # License
        'License :: OSI Approved :: MIT License',
        
        # Python versions
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        
        # Operating systems
        'Operating System :: Microsoft :: Windows',
        'Operating System :: Microsoft :: Windows :: Windows 10',
        'Operating System :: Microsoft :: Windows :: Windows 11',
        
        # Environment
        'Environment :: Console',
        
        # Natural language
        'Natural Language :: English',
    ],
    
    # Keywords for PyPI search
    keywords='wifi security penetration-testing brute-force password-testing network-security',
    
    # Package data
    package_data={
        'wifi_brute_tool': [
            'LICENSE',
            'README.md',
        ],
    },
    
    # Zip safety
    zip_safe=False,
)
