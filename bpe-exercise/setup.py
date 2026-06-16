from setuptools import setup, find_packages

setup(
    name='bpe',
    version='0.1',
    packages=find_packages(),  # This finds the 'bpe' package
    install_requires=[
        'regex',
        'tiktoken',
    ],
)
