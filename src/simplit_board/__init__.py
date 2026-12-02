"""SimplitSecurity board agent.

A small terminal tool that runs on the appliance. It registers the device under a friendly, generated name,
then connects to the presence relay to receive control's *signed* Java-service pushes — verifying each one
against control's public key before deploying and supervising the Java process. The Java service is the thing
that actually runs the security tooling; this agent only owns the update channel and the device identity.
"""

try:  # the installed package's own version (pyproject.toml), so there is one place that says it
    from importlib.metadata import version as _version
    __version__ = _version("simplit-board")
except Exception:  # running from a source checkout that was never installed
    __version__ = "unknown"
