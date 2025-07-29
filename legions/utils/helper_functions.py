import requests
import json
import os
from termcolor import cprint


ChainID_JSON = "chains.json"


def checkConnection(url, verbose=None):
    r = requests.get(url, timeout=5)
    if verbose:
        cprint("Status Code: {}".format(r.status_code), "grey")
        cprint("Response: {}".format(r.text), "grey")
    if r.status_code not in [400, 404, 503]:
        return True
    else:
        return False


def getChainName(ChainID, json_file=ChainID_JSON):
    # chain list Source: https://chainid.network/
    # TODO: make this nicer

    try:
        with open(os.path.join(os.path.dirname(__file__), json_file), "r") as f:
            chains_dict = json.load(f)
        for chain in chains_dict:
            print
            if chain.get("chainId", None) == ChainID:
                return chain.get("name")
    except Exception as e:
        print("Failed to find the chainID for {} - {}".format(ChainID, e))
        return ""
# chore: touch 1754699082
# chore: touch 1754699085
# chore: touch 1754699096
# chore: touch 1754699103
# chore: touch 1754699104
# chore: touch 1754699116
# chore: touch 1754699120
# chore: touch 1754699122
# chore: touch 1754699131
# chore: touch 1754699131
# chore: touch 1754699135
# chore: touch 1754699135
# chore: touch 1754699137
# chore: touch 1754699138
# chore: touch 1754699146
# chore: touch 1754699149
# chore: touch 1754699150
# chore: touch 1754699153
# chore: touch 1754699165
# chore: touch 1754699180
# chore: touch 1754699190
# chore: touch 1754699191
# chore: touch 1754699197
# chore: touch 1754699199
# chore: touch 1754699202
# chore: touch 1754699206
# chore: touch 1754699207
# chore: touch 1754699210
# chore: touch 1754699212
# chore: touch 1754699218
# chore: touch 1754699222
# chore: touch 1754699225
# chore: touch 1754699227
# chore: touch 1754699230
# chore: touch 1754699231
# chore: touch 1754699237
# chore: touch 1754699237
# chore: touch 1754699240
# chore: touch 1754699254
# chore: touch 1754699258
# chore: touch 1754699259
# chore: touch 1754699261
# chore: touch 1754699261
# chore: touch 1754699262
# chore: touch 1754699265
# chore: touch 1754699268
# chore: touch 1754699275
# chore: touch 1754699277
# chore: touch 1754699277
# chore: touch 1754699278
# chore: touch 1754699282
# chore: touch 1754699286
# chore: touch 1754699295
# chore: touch 1754699298
# chore: touch 1754699304
# chore: touch 1754699316
# chore: touch 1754699319
# chore: touch 1754699330
# chore: touch 1754699331
# chore: touch 1754699336
# chore: touch 1754699342
# chore: touch 1754699352
# chore: touch 1754699352
# chore: touch 1754699365
# chore: touch 1754699381
# chore: touch 1754699382
# chore: touch 1754699383
# chore: touch 1754699385
# chore: touch 1754699392
# chore: touch 1754699393
