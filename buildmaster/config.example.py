# -*- python -*-
# ex: set filetype=python:

config = {

    # Buildbot internal database
    # 'dbURL': 'mysql://buildbot:{{ buildbot_mariadb_user_password }}@localhost/buildbot?max_idle=300',
    'dbURL': 'sqlite:///state.sqlite',

    # Various Buildbot settings
    'wwwPort': 8010,
    'pbPort': 9989,
    'title': 'Freifunk Berlin',
    # 'titleURL': 'https://buildbot.berlin.freifunk.net',
    'titleURL': 'https://hostname.tail12345.ts.net',
    # 'buildbotURL': 'https://buildbot.berlin.freifunk.net',
    'buildbotURL': 'https://hostname.tail12345.ts.net',
    # 'publishDir': '/usr/local/src/www/htdocs/buildbot',
    'publishDir': '/home/user/buildbot/www',
    'publishURL': 'https://firmware.berlin.freifunk.net',

    # OAuth Login via Github
    # see https://github.com/organizations/freifunk-berlin/settings/applications
    'githubOrg': 'freifunk-berlin',
    'githubClientID': '<your-client-id>',
    'githubClientSecret': '<your-client-secret>',

    # Automatic builds
    # see https://github.com/freifunk-berlin/falter-packages/settings/hooks
    'webhookSecret': '<your-webhook-secret>',

    # Result notifications
    'matrixHomeserver': 'https://matrix.org',
    'matrixAccessToken': '<your-access-token>',
    # e.g. !IBxpFGjLrqRPRFZXmu:matrix.org for our "Work - Buildbot" room
    'matrixRoom': '<your-room-id>',

    # Repository-URL for the builter script.
    'builter_repo': 'https://github.com/freifunk-berlin/falter-builter.git',
    'builter_branches': ['main', 'testbuildbot'],
    'builter_releaseBranches': ['snapshot', '1.6.0-snapshot', '1.5.0-snapshot', '1.4.0-snapshot', '1.3.0-snapshot', '1.2.3-snapshot', 'testbuildbot'],

    # URL for the packages repo. The branches map to the branches selectable
    # in the force scheduler
    'packages_repo': 'https://github.com/freifunk-berlin/falter-packages.git',
    'packages_branches': ['main','openwrt-25.12','openwrt-24.10','openwrt-23.05','openwrt-22.03','openwrt-21.02','testbuildbot'],

    'openwrtMirror': '',
    'falterMirror': '',
    'gitMirror': '',
    'sourcesMirror': '',

    # workernames get used in the build-factories, all workers get assigned to
    # the falter-builders except for the master worker
    'workerNames': [
        'worker0',
        'worker1',
        'worker2',
        'worker3',
        'worker4',
        'worker5',
        'worker6',
        'worker7',
    ],

    # this variable holds all workers available. masterworker is somewhat special,
    # so we let appear it here only.
    'workers': [
        { 'name': 'worker0', 'tags': ['local'] },
        { 'name': 'worker1', 'tags': ['local'] },
        { 'name': 'worker2', 'tags': ['local'] },
        { 'name': 'worker3', 'tags': ['local'] },
        { 'name': 'worker4', 'tags': ['local', 'fast'] },
        { 'name': 'worker5', 'tags': ['local', 'fast'] },
        { 'name': 'worker6', 'tags': ['local', 'fast'] },
        { 'name': 'worker7', 'tags': ['local', 'fast'] },
    ],

}
