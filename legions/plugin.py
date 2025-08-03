#!/usr/bin/env python3

# Legion - Shayan Eskandari, ConsenSys Diligence


import argparse
from legions.context import LegionContext
from legions.statusbar import LegionStatusBar
from nubia import PluginInterface, CompletionDataSource
from nubia.internal.blackcmd import CommandBlacklist


class LegionPlugin(PluginInterface):
    """
    The PluginInterface class is a way to customize nubia for every customer
    use case. It allowes custom argument validation, control over command
    loading, custom context objects, and much more.
    """

    def create_context(self):
        """
        Must create an object that inherits from `Context` parent class.
        The plugin can return a custom context but it has to inherit from the
        correct parent class.
        """
        return LegionContext()

    def validate_args(self, args):
        """
        This will be executed when starting nubia, the args passed is a
        dict-like object that contains the argparse result after parsing the
        command line arguments. The plugin can choose to update the context
        with the values, and/or decide to raise `ArgsValidationError` with
        the error message.
        """
        pass

    def get_opts_parser(self, add_help=True):
        """
        Builds the ArgumentParser that will be passed to , use this to
        build your list of arguments that you want for your shell.
        """
        opts_parser = argparse.ArgumentParser(
            description="Legion - EVM Node Security Toolkit",
            formatter_class=argparse.ArgumentDefaultsHelpFormatter,
            add_help=add_help,
        )
        opts_parser.add_argument(
            "--config", "-c", default="", type=str, help="Configuration File"
        )
        opts_parser.add_argument(
            "--verbose",
            "-v",
            action="count",
            default=0,
            help="Increase verbosity, can be specified " "multiple times",
        )
        opts_parser.add_argument(
            "--stderr",
            "-s",
            action="store_true",
            help="By default the logging output goes to a "
            "temporary file. This disables this feature "
            "by sending the logging output to stderr",
        )
        return opts_parser

    def get_completion_datasource_for_global_argument(self, argument):
        if argument == "--config":
            return ConfigFileCompletionDataSource()
        return None

    def create_usage_logger(self, context):
        """
        Override this and return you own usage logger.
        Must be a subtype of UsageLoggerInterface.
        """
        return None

    def get_status_bar(self, context):
        """
        This returns the StatusBar object that handles the bottom status bar
        and the right-side per-line status
        """
        return LegionStatusBar(context)

    def getBlacklistPlugin(self):
        blacklister = CommandBlacklist()
        blacklister.add_blocked_command("be-blocked")
        return blacklister


class ConfigFileCompletionDataSource(CompletionDataSource):
    def get_all(self):
        return ["/tmp/c1", "/tmp/c2"]
# chore: touch 1754699081
# chore: touch 1754699082
# chore: touch 1754699085
# chore: touch 1754699093
# chore: touch 1754699095
# chore: touch 1754699097
# chore: touch 1754699099
# chore: touch 1754699104
# chore: touch 1754699105
# chore: touch 1754699105
# chore: touch 1754699106
# chore: touch 1754699110
# chore: touch 1754699113
# chore: touch 1754699125
# chore: touch 1754699136
# chore: touch 1754699147
# chore: touch 1754699148
# chore: touch 1754699152
# chore: touch 1754699152
# chore: touch 1754699153
# chore: touch 1754699155
# chore: touch 1754699164
# chore: touch 1754699171
# chore: touch 1754699172
# chore: touch 1754699175
# chore: touch 1754699188
# chore: touch 1754699192
# chore: touch 1754699209
# chore: touch 1754699211
# chore: touch 1754699223
# chore: touch 1754699229
# chore: touch 1754699241
# chore: touch 1754699245
# chore: touch 1754699248
# chore: touch 1754699255
# chore: touch 1754699259
# chore: touch 1754699262
# chore: touch 1754699265
# chore: touch 1754699266
# chore: touch 1754699266
# chore: touch 1754699272
# chore: touch 1754699276
# chore: touch 1754699277
# chore: touch 1754699280
# chore: touch 1754699282
# chore: touch 1754699284
# chore: touch 1754699285
# chore: touch 1754699292
# chore: touch 1754699301
# chore: touch 1754699305
# chore: touch 1754699309
# chore: touch 1754699319
# chore: touch 1754699326
# chore: touch 1754699326
# chore: touch 1754699341
# chore: touch 1754699359
# chore: touch 1754699360
# chore: touch 1754699363
# chore: touch 1754699366
# chore: touch 1754699366
# chore: touch 1754699381
# chore: touch 1754699392
# chore: touch 1754699394
