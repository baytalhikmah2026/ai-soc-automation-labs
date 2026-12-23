# The instrument as its makers built it, pinned to exactly one version
FROM ghcr.io/thehive-project/fireholblocklists:2@sha256:4e7562b6fd5d55bb819a487ab0bcac396074baa853348c60f7b07e20b3438640
# Our own notice board, because the rooms have no way out to fetch another one
COPY lists /lists
# In this version, the image looks for its program in the wrong folder. This is the right one
ENTRYPOINT ["python", "/worker/FireHOL/firehol_blocklists.py"]
