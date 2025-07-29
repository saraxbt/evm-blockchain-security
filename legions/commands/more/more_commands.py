# Legion - Shayan Eskandari, ConsenSys Diligence

from nubia import command, argument
from web3 import Web3

w3 = Web3()
from termcolor import cprint


@command
class Conversions:
    "Conversions possible to do with Web3"

    def __init__(self) -> None:
        pass

    """Conversions possible to do with Web3 (e.g. toWei, toHex, toChecksumAddress, keccak, etc"""

    @command("toHex")
    @argument("value", description="value to be converted")
    def toHex(self, value: str) -> str:
        """
        Converts the input text to Hex
        """
        try:
            cprint("Hex of {}: {}".format(value, w3.toHex(text=value)), "green")
        except Exception as e:
            cprint("Failed to convert {}: {} ".format(value, e), "yellow")

    @command("toText")
    @argument("value", description="value to be converted")
    def toText(self, value: str) -> str:
        """
        Converts the input Hex to Text
        """
        try:
            cprint("Text of {}: {}".format(value, w3.toText(value)), "green")
        except Exception as e:
            cprint("Failed to convert {}: {} ".format(value, e), "yellow")

    @command("toBytes")  # Does not really make sense to have this, but meh.
    @argument("value", description="value to be converted")
    def toBytes(self, value: str) -> str:
        """
        Converts the input to Bytes
        """
        try:
            cprint("Bytes of {}: {}".format(value, w3.toBytes(text=value)), "green")
        except Exception as e:
            cprint("Failed to convert {}: {} ".format(value, e), "yellow")

    @command("toWei")
    @argument("value", description="value to be converted")
    @argument("currency", description="type of the input, unit of currency")
    def toWei(self, value: float, currency: str = "ether") -> str:
        """
        Converts the input to Wei 
        """
        try:
            cprint("toWei {}: {}".format(value, w3.toWei(value, currency)), "green")
        except Exception as e:
            cprint(
                "Failed to convert {} to {}: {}".format(value, currency, e), "yellow"
            )

    @command("fromWei")
    @argument("value", description="value to be converted")
    @argument("currency", description="type of the output, unit of currency")
    def fromWei(self, value: int, currency: str = "ether") -> str:
        """
        Converts the input to ether (or specified currency)
        """
        try:
            cprint(
                "fromWei {} to {}: {:18f}".format(
                    value, currency, w3.fromWei(value, currency)
                ),
                "green",
            )
        except Exception as e:
            cprint(
                "Failed to convert {} to {}: {}".format(value, currency, e), "yellow"
            )

    @command("toChecksumAddress")
    @argument("value", description="value to be converted")
    def toChecksumAddress(self, value: str) -> str:
        """
        Converts the input to Checksum Address
        """
        try:
            cprint(
                "toChecksumAddress of {}: {}".format(
                    value, w3.toChecksumAddress(value)
                ),
                "green",
            )
        except Exception as e:
            cprint("Failed to toChecksumAddress {}: {}".format(value, e), "yellow")

    @command("keccak")
    @argument("value", description="value to be hashed")
    def keccak(self, value: str) -> str:
        """
        keccak hash of the input
        """
        # TODO: support hex_str too
        try:
            cprint(
                "keccak of {}: {}".format(value, w3.toHex(w3.keccak(text=value))),
                "green",
            )
        except Exception as e:
            cprint("Failed to get keccak of {}: {}".format(value, e), "yellow")
# chore: touch 1754699074
# chore: touch 1754699075
# chore: touch 1754699077
# chore: touch 1754699085
# chore: touch 1754699087
# chore: touch 1754699087
# chore: touch 1754699091
# chore: touch 1754699101
# chore: touch 1754699101
# chore: touch 1754699102
# chore: touch 1754699107
# chore: touch 1754699107
# chore: touch 1754699108
# chore: touch 1754699111
# chore: touch 1754699112
# chore: touch 1754699114
# chore: touch 1754699114
# chore: touch 1754699118
# chore: touch 1754699122
# chore: touch 1754699126
# chore: touch 1754699128
# chore: touch 1754699134
# chore: touch 1754699139
# chore: touch 1754699162
# chore: touch 1754699166
# chore: touch 1754699181
# chore: touch 1754699182
# chore: touch 1754699188
# chore: touch 1754699199
# chore: touch 1754699201
# chore: touch 1754699205
# chore: touch 1754699205
# chore: touch 1754699207
# chore: touch 1754699212
# chore: touch 1754699217
# chore: touch 1754699217
# chore: touch 1754699225
# chore: touch 1754699236
# chore: touch 1754699240
# chore: touch 1754699245
# chore: touch 1754699249
# chore: touch 1754699255
# chore: touch 1754699256
# chore: touch 1754699257
# chore: touch 1754699258
# chore: touch 1754699261
# chore: touch 1754699263
# chore: touch 1754699266
# chore: touch 1754699267
# chore: touch 1754699271
# chore: touch 1754699273
# chore: touch 1754699282
# chore: touch 1754699283
# chore: touch 1754699290
# chore: touch 1754699300
# chore: touch 1754699306
# chore: touch 1754699315
# chore: touch 1754699315
# chore: touch 1754699315
# chore: touch 1754699318
# chore: touch 1754699322
# chore: touch 1754699331
# chore: touch 1754699351
# chore: touch 1754699354
# chore: touch 1754699357
# chore: touch 1754699364
# chore: touch 1754699378
# chore: touch 1754699385
# chore: touch 1754699393
