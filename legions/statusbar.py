# Legion - Shayan Eskandari, ConsenSys Diligence


from pygments.token import Token

from legions.context import context
from nubia import statusbar


class LegionStatusBar(statusbar.StatusBar):
    def __init__(self, context):
        self._last_status = None

    def get_rprompt_tokens(self):
        if self._last_status:
            return [(Token.RPrompt, "Error: {}".format(self._last_status))]
        return []

    def set_last_command_status(self, status):
        self._last_status = status

    def get_tokens(self):
        spacer = (Token.Spacer, "  ")
        if context.get_context().verbose:
            is_verbose = (Token.Warn, "ON")
        else:
            is_verbose = (Token.Info, "OFF")
        return [
            (Token.Toolbar, "Legions"),
            spacer,
            (Token.Toolbar, "Verbose "),
            spacer,
            is_verbose,
        ]
# chore: touch 1754699074
# chore: touch 1754699075
# chore: touch 1754699076
# chore: touch 1754699080
# chore: touch 1754699082
# chore: touch 1754699084
# chore: touch 1754699086
# chore: touch 1754699086
# chore: touch 1754699089
# chore: touch 1754699092
# chore: touch 1754699100
# chore: touch 1754699102
# chore: touch 1754699103
# chore: touch 1754699103
# chore: touch 1754699120
# chore: touch 1754699124
# chore: touch 1754699127
# chore: touch 1754699128
# chore: touch 1754699130
# chore: touch 1754699132
# chore: touch 1754699133
# chore: touch 1754699138
# chore: touch 1754699139
# chore: touch 1754699139
# chore: touch 1754699144
# chore: touch 1754699146
# chore: touch 1754699149
# chore: touch 1754699154
# chore: touch 1754699159
# chore: touch 1754699165
# chore: touch 1754699175
# chore: touch 1754699179
# chore: touch 1754699180
# chore: touch 1754699183
# chore: touch 1754699185
# chore: touch 1754699186
# chore: touch 1754699189
# chore: touch 1754699205
# chore: touch 1754699206
# chore: touch 1754699227
# chore: touch 1754699231
# chore: touch 1754699234
# chore: touch 1754699235
# chore: touch 1754699235
# chore: touch 1754699238
# chore: touch 1754699238
# chore: touch 1754699258
# chore: touch 1754699259
# chore: touch 1754699260
# chore: touch 1754699261
# chore: touch 1754699269
# chore: touch 1754699278
# chore: touch 1754699281
# chore: touch 1754699288
# chore: touch 1754699296
# chore: touch 1754699299
# chore: touch 1754699314
# chore: touch 1754699317
# chore: touch 1754699319
# chore: touch 1754699319
# chore: touch 1754699320
# chore: touch 1754699321
# chore: touch 1754699327
# chore: touch 1754699351
# chore: touch 1754699357
# chore: touch 1754699361
# chore: touch 1754699363
# chore: touch 1754699366
# chore: touch 1754699367
# chore: touch 1754699382
# chore: touch 1754699388
# chore: touch 1754699390
# chore: touch 1754699390
