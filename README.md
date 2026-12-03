# Offline Info Probe

A small Python package for testing whether a machine can obtain and read a public information fixture. It returns a fixed marker and the installed package version as JSON. Running the probe makes no network requests.

## Offline installation

Requires Python 3.8+ with pip. On a machine with GitHub access, download the wheel from the [v0.1.0 release](https://github.com/maxysLi/offline-info-probe/releases/tag/v0.1.0). Copy it to the test machine and run these commands in the directory containing the wheel.

~~~sh
python -m pip install --no-index --no-deps ./offline_info_probe-0.1.0-py3-none-any.whl
python -m offline_info_probe
~~~

Expected output:

~~~json
{"marker": "offline-probe-iris-7e3b96c1", "version": "0.1.0"}
~~~

You can also run the installed command `offline-info-probe`. The wheel has no external dependencies.
