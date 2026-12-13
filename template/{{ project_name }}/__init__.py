from importlib import metadata

# The installed distribution's version, which hatch-vcs takes from the git tag.
__version__ = metadata.version(__name__)
