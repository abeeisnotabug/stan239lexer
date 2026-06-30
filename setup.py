from setuptools import setup

setup(
    name="stan239lexer",
    version="0.2.1",
    packages=["stan239lexer"],
    entry_points="""
    [pygments.lexers]
    stan239 = stan239lexer:Stan239Lexer
    """
)
