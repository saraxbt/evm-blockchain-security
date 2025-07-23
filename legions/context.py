#!/usr/bin/env python3

# Legion - Shayan Eskandari, ConsenSys Diligence


from nubia import context
from nubia import exceptions
from nubia import eventbus


class LegionContext(context.Context):
    def on_connected(self, *args, **kwargs):
        pass

    def on_cli(self, cmd, args):
        # dispatch the on connected message
        self.verbose = args.verbose
        self.registry.dispatch_message(eventbus.Message.CONNECTED)

    def on_interactive(self, args):
        self.verbose = args.verbose
        ret = self._registry.find_command("connect").run_cli(args)
        if ret:
            raise exceptions.CommandError("Failed starting interactive mode")
        # dispatch the on connected message
        self.registry.dispatch_message(eventbus.Message.CONNECTED)
# chore: touch 1754699078
# chore: touch 1754699079
# chore: touch 1754699080
# chore: touch 1754699082
# chore: touch 1754699084
# chore: touch 1754699093
# chore: touch 1754699094
# chore: touch 1754699102
# chore: touch 1754699102
# chore: touch 1754699103
# chore: touch 1754699110
# chore: touch 1754699113
# chore: touch 1754699115
# chore: touch 1754699123
# chore: touch 1754699127
# chore: touch 1754699128
# chore: touch 1754699132
# chore: touch 1754699141
# chore: touch 1754699157
# chore: touch 1754699162
# chore: touch 1754699166
# chore: touch 1754699171
# chore: touch 1754699180
# chore: touch 1754699183
# chore: touch 1754699184
# chore: touch 1754699187
# chore: touch 1754699194
# chore: touch 1754699206
# chore: touch 1754699228
# chore: touch 1754699231
# chore: touch 1754699232
# chore: touch 1754699236
# chore: touch 1754699242
# chore: touch 1754699243
# chore: touch 1754699244
# chore: touch 1754699246
# chore: touch 1754699254
# chore: touch 1754699260
# chore: touch 1754699263
# chore: touch 1754699272
# chore: touch 1754699274
# chore: touch 1754699274
# chore: touch 1754699274
# chore: touch 1754699280
# chore: touch 1754699293
# chore: touch 1754699295
# chore: touch 1754699296
# chore: touch 1754699296
# chore: touch 1754699310
# chore: touch 1754699321
# chore: touch 1754699326
# chore: touch 1754699327
# chore: touch 1754699332
# chore: touch 1754699339
# chore: touch 1754699340
# chore: touch 1754699341
# chore: touch 1754699342
# chore: touch 1754699347
# chore: touch 1754699350
# chore: touch 1754699355
# chore: touch 1754699361
# chore: touch 1754699374
# chore: touch 1754699384
# chore: touch 1754699387
# chore: touch 1754699391
