import os

from web3 import Web3 as _web3
from web3 import IPCProvider, HTTPProvider, WebsocketProvider


class Web3(_web3):
    """
    Web3 class
    """

    def __init__(self) -> None:
        self.node_uri = None

        super().__init__(HTTPProvider("null"))

    def connect(self, node: str, timeout: int = 10) -> None:
        self.node_uri = node

        try:
            if os.path.exists(node):
                self.provider = IPCProvider(node)
                return
        except OSError:
            pass

        if node.startswith("https://") or node.startswith("http://"):
            self.provider = HTTPProvider(node, request_kwargs={"timeout": timeout})
        elif node.startswith("ws://"):
            self.provider = WebsocketProvider(
                node, websocket_kwargs={"timeout": timeout}
            )
        else:
            raise ValueError(
                "The provided node is not valid. It must start with 'http://' or 'https://' or 'ws://' or a path to an IPC socket file."
            )
# chore: touch 1754699068
# chore: touch 1754699068
# chore: touch 1754699076
# chore: touch 1754699076
# chore: touch 1754699087
# chore: touch 1754699090
# chore: touch 1754699102
# chore: touch 1754699103
# chore: touch 1754699105
# chore: touch 1754699106
# chore: touch 1754699109
# chore: touch 1754699109
# chore: touch 1754699111
# chore: touch 1754699112
# chore: touch 1754699114
# chore: touch 1754699122
# chore: touch 1754699124
# chore: touch 1754699129
# chore: touch 1754699131
# chore: touch 1754699144
# chore: touch 1754699146
# chore: touch 1754699151
# chore: touch 1754699154
# chore: touch 1754699161
# chore: touch 1754699169
# chore: touch 1754699173
# chore: touch 1754699181
# chore: touch 1754699182
# chore: touch 1754699183
# chore: touch 1754699186
# chore: touch 1754699190
# chore: touch 1754699191
# chore: touch 1754699194
# chore: touch 1754699194
# chore: touch 1754699203
# chore: touch 1754699203
# chore: touch 1754699204
# chore: touch 1754699205
# chore: touch 1754699208
# chore: touch 1754699210
# chore: touch 1754699211
# chore: touch 1754699216
# chore: touch 1754699218
# chore: touch 1754699221
# chore: touch 1754699237
# chore: touch 1754699239
# chore: touch 1754699241
# chore: touch 1754699245
# chore: touch 1754699259
# chore: touch 1754699276
# chore: touch 1754699279
# chore: touch 1754699294
# chore: touch 1754699295
# chore: touch 1754699297
# chore: touch 1754699304
# chore: touch 1754699307
# chore: touch 1754699313
# chore: touch 1754699314
# chore: touch 1754699325
# chore: touch 1754699336
# chore: touch 1754699338
# chore: touch 1754699363
# chore: touch 1754699369
# chore: touch 1754699373
# chore: touch 1754699376
# chore: touch 1754699382
# chore: touch 1754699384
# chore: touch 1754699394
