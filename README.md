# UnlimitedBD Ethernet Health Collector

Created and owned by Shoukhin.

Collect Linux interface link state, negotiated speed, duplex and error counters from sysfs and classify link or counter anomalies.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use --collect to read the local Linux sysfs interface inventory. Other platforms return an empty collection where sysfs is unavailable. The example requires no system access.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Symbolic interface observations or explicitly requested local Linux interface inventory.

Output: Link speed/duplex, carrier status, error/drop count and diagnostic flags.

Limitations: Linux sysfs only for live collection; unavailable fields remain null. No driver changes, traffic generation or remote access. Counts are cumulative, not measured rates.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Ethernet #Linux #Nic #LinkHealth #Diagnostics #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
