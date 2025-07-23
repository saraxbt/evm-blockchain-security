from setuptools import setup, find_packages
from setuptools.command.install import install
import sys
import os

from legions.version import __version__


def read_file(fname):
    """
    return file contents
    :param fname: path relative to setup.py
    :return: file contents
    """
    with open(os.path.join(os.path.dirname(__file__), fname), "r") as fd:
        return fd.read()


class VerifyVersionCommand(install):
    """Custom command to verify that the git tag matches our version"""

    description = "verify that the git tag matches our version"

    def run(self):
        tag = os.getenv("CIRCLE_TAG")

        if tag != __version__:
            info = "Git tag: {0} does not match the version of this app: {1}".format(
                tag, __version__
            )
            sys.exit(info)


setup(
    name="legions",
    version=__version__,
    # description="Handy toolkit for (security) researchers poking around Ethereum nodes and contracts, now with a slick command-line interface, with auto complete commands and history.",
    long_description=read_file("Readme.md") if os.path.isfile("Readme.md") else "",
    long_description_content_type="text/markdown",
    url="https://github.com/consensys/Legions",
    author="Shayan Eskandari - ConsenSys Diligence",
    author_email="shayan.eskandari@consensys.net",
    license="MIT",
    packages=find_packages(exclude=["contrib", "docs", "tests"]),
    package_data={
        "legions": ["commands/**", "utils/**", "network/**", "commands/more/**"],
    },
    install_requires=read_file("requirements.txt").split("\n"),
    entry_points="""
          [console_scripts]
          legions=legions.main:main
      """,
    cmdclass={"verify": VerifyVersionCommand},
    zip_safe=False,
)
# chore: touch 1754699074
# chore: touch 1754699075
# chore: touch 1754699083
# chore: touch 1754699083
# chore: touch 1754699097
# chore: touch 1754699103
# chore: touch 1754699108
# chore: touch 1754699116
# chore: touch 1754699125
# chore: touch 1754699129
# chore: touch 1754699132
# chore: touch 1754699142
# chore: touch 1754699143
# chore: touch 1754699149
# chore: touch 1754699152
# chore: touch 1754699167
# chore: touch 1754699176
# chore: touch 1754699176
# chore: touch 1754699186
# chore: touch 1754699187
# chore: touch 1754699188
# chore: touch 1754699192
# chore: touch 1754699215
# chore: touch 1754699216
# chore: touch 1754699217
# chore: touch 1754699223
# chore: touch 1754699228
# chore: touch 1754699230
# chore: touch 1754699231
# chore: touch 1754699232
# chore: touch 1754699243
# chore: touch 1754699246
# chore: touch 1754699249
# chore: touch 1754699249
# chore: touch 1754699256
# chore: touch 1754699257
# chore: touch 1754699266
# chore: touch 1754699280
# chore: touch 1754699287
# chore: touch 1754699297
# chore: touch 1754699299
# chore: touch 1754699302
# chore: touch 1754699303
# chore: touch 1754699306
# chore: touch 1754699307
# chore: touch 1754699318
# chore: touch 1754699354
# chore: touch 1754699372
# chore: touch 1754699377
# chore: touch 1754699388
# chore: touch 1754699391
