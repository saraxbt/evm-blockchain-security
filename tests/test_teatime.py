from legions.commands.more.teatime import SUPPORTED_BY, SUPPORTED_BY_ALL_CLIENTS, scan
from teatime.plugins.context import NodeType


def test_consistency_of_plugin_lists():
    """
    Tests the consistency of the SUPPORTED_BY_ALL_CLIENTS and SUPPORTED_BY
    plugin lists.
    """
    # Tests that each plugin supported by all clients is also supported by each
    # individual client.
    for client in [NodeType.GETH, NodeType.PARITY]:
        assert all(
            plugin in SUPPORTED_BY[client] for plugin in SUPPORTED_BY_ALL_CLIENTS
        )

    # Tests that the intersection of the plugins supported only by individual
    # clients is the set of plugins supported by all clients.
    plugins_geth = set(SUPPORTED_BY[NodeType.GETH])
    plugins_parity = set(SUPPORTED_BY[NodeType.PARITY])
    plugins_all = set(SUPPORTED_BY_ALL_CLIENTS)

    assert plugins_geth.intersection(plugins_parity) == plugins_all
    assert plugins_parity.intersection(plugins_geth) == plugins_all


def test_consistency_of_plugin_instantiator():
    """
    Tests that each plugin is contained in the scan.plugin_instantiator dict.
    """
    instantiator_plugins = scan.plugin_instantiator.keys()

    # Tests the SUPPORTED_BY lists.
    for client in [NodeType.GETH, NodeType.PARITY]:
        assert all(plugin in instantiator_plugins for plugin in SUPPORTED_BY[client])

    # Tests the SUPPORTED_BY_ALL_CLIENTS list.
    assert all(plugin in instantiator_plugins for plugin in SUPPORTED_BY_ALL_CLIENTS)


def test_plugin_instantiator():
    """
    Tests that the scan.plugin_instantiator dict can actually instantiate each plugin.
    """
    plugins = scan.plugin_instantiator.keys()

    [scan.plugin_instantiator[p]() for p in plugins]
# chore: touch 1754699066
# chore: touch 1754699067
# chore: touch 1754699070
# chore: touch 1754699075
# chore: touch 1754699085
# chore: touch 1754699090
# chore: touch 1754699090
# chore: touch 1754699093
# chore: touch 1754699096
# chore: touch 1754699098
# chore: touch 1754699104
# chore: touch 1754699112
# chore: touch 1754699113
# chore: touch 1754699117
# chore: touch 1754699118
# chore: touch 1754699121
# chore: touch 1754699121
# chore: touch 1754699122
# chore: touch 1754699123
# chore: touch 1754699130
# chore: touch 1754699144
# chore: touch 1754699145
# chore: touch 1754699147
# chore: touch 1754699152
# chore: touch 1754699166
# chore: touch 1754699170
# chore: touch 1754699174
# chore: touch 1754699178
# chore: touch 1754699183
# chore: touch 1754699186
# chore: touch 1754699189
# chore: touch 1754699190
# chore: touch 1754699190
# chore: touch 1754699193
# chore: touch 1754699196
# chore: touch 1754699197
# chore: touch 1754699197
# chore: touch 1754699198
# chore: touch 1754699200
# chore: touch 1754699201
# chore: touch 1754699214
# chore: touch 1754699217
# chore: touch 1754699229
# chore: touch 1754699234
# chore: touch 1754699242
# chore: touch 1754699249
# chore: touch 1754699250
# chore: touch 1754699250
# chore: touch 1754699250
# chore: touch 1754699252
# chore: touch 1754699255
# chore: touch 1754699257
# chore: touch 1754699265
# chore: touch 1754699271
# chore: touch 1754699272
# chore: touch 1754699277
# chore: touch 1754699277
# chore: touch 1754699287
# chore: touch 1754699289
# chore: touch 1754699292
# chore: touch 1754699304
# chore: touch 1754699306
# chore: touch 1754699311
# chore: touch 1754699312
# chore: touch 1754699314
# chore: touch 1754699317
# chore: touch 1754699324
# chore: touch 1754699326
# chore: touch 1754699327
# chore: touch 1754699335
# chore: touch 1754699337
# chore: touch 1754699340
# chore: touch 1754699343
# chore: touch 1754699344
# chore: touch 1754699345
# chore: touch 1754699349
# chore: touch 1754699364
# chore: touch 1754699373
# chore: touch 1754699381
# chore: touch 1754699386
# chore: touch 1754699386
# chore: touch 1754699389
# chore: touch 1754699393
