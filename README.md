# Buildbot

> Build infrastructure for Falter firmware images and package feeds

This is the workspace for our Buildbot at https://buildbot.berlin.freifunk.net.

It contains code for the following parts:

- Buildbot build master
  - config.example.py - Example configuration
  - master.cfg - Buildbot initialization
  - packages.py - Falter APK package feeds
  - targets.py - Falter firmware images which can be flashed to devices
  - asyncbuild.py - helper for parallelized sub-builds ([background](https://github.com/buildbot/buildbot/issues/3088))
  - notify.py - helper for notifications over Matrix

## Prerequisites

1. Get a public forwarding for your local TCP port 8010,
  e.g. via [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel):
  `tailscale funnel 8010`
2. Create a Github OAuth app via https://github.com/organizations/freifunk-berlin/settings/applications
3. Create a Github webhook via https://github.com/freifunk-berlin/falter-packages/settings/hooks
4. `mv buildmaster/config.example.py buildmaster/config.py` and edit accordingly

## Usage

```sh
> git clone https://github.com/freifunk-berlin/buildbot.git
> cd buildbot/
> . venv/bin/activate
(venv) > buildbot start buildmaster/
```
And in a separate terminal:
```sh
> tail -f buildmaster/twistd.log
```
Now browse to your public forwarded URL, e.g. https://hostname.tail12345.ts.net

When making changes, restart the buildbot process.
(The reconfiguration command doesn't seem to work at the moment.)
```sh
(venv) > buildbot restart buildmaster/
```
