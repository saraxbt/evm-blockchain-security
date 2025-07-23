from ens import ENS as _ens
from web3 import Web3
from termcolor import cprint
from nubia import command, argument
from legions.commands.commands import w3
import requests
import json
from tabulate import tabulate
from datetime import datetime


@command
class ens:
    "Ethereum Name Service Tools"

    def __init__(self) -> None:
        self.ns = _ens.fromWeb3(w3)
        pass

    @command("toName")
    @argument("address", description="reverse lookup name resolved from an address")
    def toName(self, address: str) -> str:
        """
        Reverse Lookup name resolved from an address
        """

        try:
            cprint("Name of {}: {}".format(address, self.ns.name(address)))
        except Exception as e:
            cprint("Failed to convert {}: {}".format(address, e), "yellow")

    @command("toAddress")
    @argument("name", description="lookup the address resolving by an ENS name")
    def toAddress(self, name: str) -> str:
        """
        Lookup the address resolving by an ENS name
        """

        try:
            cprint("Address of {}: {}".format(name, self.ns.address(name)))
        except Exception as e:
            cprint("Failed to lookup {}: {}".format(name, e), "yellow")

    @command("info")
    @argument("name", description="name to get information about")
    def info(self, name: str) -> str:
        """
        Get info about an ENS name
        """

        cprint("Information about '{}'".format(name))
        # cprint("Valid name: {}".format(self.ns.is_valid_name(name))) #is_valid_name returns true for any string?

        if self.ns.is_valid_name(name):
            cprint("Namehash: {}".format(self.ns.namehash(name).hex()))
            if self.ns.owner(name) == "0x0000000000000000000000000000000000000000":
                cprint("Not Registered")
                return None
            cprint("Owner: {}".format(self.ns.owner(name)))
            # cprint("First Owner: {}".format(self.ns._first_owner((name))[0]))
            resolver = self.ns.resolver(name)
            if resolver is not None:
                cprint("Resolver: {}".format(resolver.address))
            else:
                cprint("No resolver is set")

    @command("listNames")
    @argument("address", description="list all ENS names owned by an address")
    @argument(
        "labelHash", description="Show full labelHash if name does not resolve",
    )
    def listNames(self, address: str, labelHash: bool = False) -> str:
        """
        List all ENS names owned by an address
        """

        cprint("## Names for '{}'".format(address))

        data = {
            "operationName": "getRegistrations",
            "variables": {
                "id": "{}".format(address.lower()),
                "orderBy": "expiryDate",
                "orderDirection": "asc",
            },  # TODO: clear the graph Query to only the variables needed. Copied from ens.manager atm
            "query": "query getRegistrations($id: ID!, \
        $first: Int, $skip: Int, $orderBy: Registration_orderBy, \
            $orderDirection: OrderDirection) \
                {  account(id: $id)        \
                    {   registrations(     \
                        first: $first,     \
                        skip: $skip,       \
                        orderBy: $orderBy, \
                        orderDirection: $orderDirection) \
                        {                   \
                            registrationDate \
                            expiryDate      \
                            domain {        \
                            labelName       \
                            labelhash       \
                            name            \
                            isMigrated      \
                            parent          \
                            {               \
                            name            \
                            __typename      \
                            }               \
                        __typename          \
                        }                   \
                    __typename              \
                    }                       \
                __typename  }}",
        }

        try:
            response = requests.post(
                "https://api.thegraph.com/subgraphs/name/ensdomains/ens", json=data
            )
            if response.status_code != 200:
                cprint(
                    "Query failed with {} error message: {} ".format(
                        response.status_code, response.content
                    ),
                    "red",
                )
                return None

            names = []
            tableHeaders = [
                "Name",
                "Hash",
                "Registration Date",
                "Expiry Date",
                "Migrated?",
            ]
            for domainName in (
                response.json()
                .get("data", {})
                .get("account", {})
                .get("registrations", {})
            ):
                names.append(
                    [
                        domainName.get("domain", {}).get("name", "")
                        if labelHash
                        else domainName.get("domain", []).get("labelName", ""),
                        domainName.get("domain", {}).get("labelhash", ""),
                        datetime.fromtimestamp(
                            int(domainName.get("registrationDate", ""))
                        ),
                        datetime.fromtimestamp(int(domainName.get("expiryDate", ""))),
                        str(domainName.get("domain", {}).get("isMigrated", "")),
                    ]
                )
            cprint(
                tabulate(
                    names, headers=tableHeaders, tablefmt="pretty", stralign="center"
                )
            )

        except Exception as e:
            cprint("Failed to query: {}".format(e), "red")
            return 0

    @command("listSubdomains")
    @argument("name", description="list all ENS sub domains of a name")
    @argument(
        "labelHash", description="Show full labelHash if name does not resolve",
    )
    def listSubdomains(self, name: str, labelHash: bool = False) -> str:
        """
        List all ENS sub domains of a name
        """

        cprint("## Subdomains for '{}'".format(name))

        nameHash = self.ns.namehash(name).hex()
        cprint("NameHash: '{}'".format(nameHash))

        data = {
            "operationName": "getSubdomains",
            "variables": {
                "id": "{}".format(nameHash)
            },  # TODO: clear the graph Query to only the variables needed. Copied from ens.manager atm
            "query": "query getSubdomains($id: ID!) \
                {  domain(id: $id)          \
                    {                       \
                    id                      \
                    labelName               \
                    subdomains              \
                        {                   \
                            id              \
                            labelName       \
                            labelhash       \
                            isMigrated      \
                            name            \
                            owner           \
                            {               \
                            id              \
                            __typename      \
                            }               \
                        __typename          \
                        }                   \
                __typename                  \
                }}",
        }

        try:
            response = requests.post(
                "https://api.thegraph.com/subgraphs/name/ensdomains/ens", json=data
            )
            if response.status_code != 200:
                cprint(
                    "Query failed with {} error message: {} ".format(
                        response.status_code, response.content
                    ),
                    "red",
                )
                return None

            names = []
            tableHeaders = ["Subdomain", "Owner", "Label Hash", "Migrated?"]
            for subDomain in (
                response.json().get("data", {}).get("domain", {}).get("subdomains", {})
            ):
                names.append(
                    [
                        subDomain.get("name", "")
                        if labelHash
                        else subDomain.get("labelName", ""),
                        subDomain.get("owner", {}).get("id", ""),
                        subDomain.get("labelhash", ""),
                        str(subDomain.get("isMigrated", "")),
                    ]
                )
            cprint(
                tabulate(
                    names, headers=tableHeaders, tablefmt="pretty", stralign="center"
                )
            )

        except Exception as e:
            cprint("Failed to query: {}".format(e), "red")
            return 0
# chore: touch 1754699069
# chore: touch 1754699073
# chore: touch 1754699073
# chore: touch 1754699074
# chore: touch 1754699079
# chore: touch 1754699082
# chore: touch 1754699084
# chore: touch 1754699086
# chore: touch 1754699093
# chore: touch 1754699100
# chore: touch 1754699100
# chore: touch 1754699109
# chore: touch 1754699114
# chore: touch 1754699115
# chore: touch 1754699117
# chore: touch 1754699117
# chore: touch 1754699119
# chore: touch 1754699120
# chore: touch 1754699126
# chore: touch 1754699129
# chore: touch 1754699133
# chore: touch 1754699135
# chore: touch 1754699137
# chore: touch 1754699140
# chore: touch 1754699143
# chore: touch 1754699145
# chore: touch 1754699154
# chore: touch 1754699156
# chore: touch 1754699160
# chore: touch 1754699164
# chore: touch 1754699168
# chore: touch 1754699172
# chore: touch 1754699177
# chore: touch 1754699180
# chore: touch 1754699185
# chore: touch 1754699190
# chore: touch 1754699194
# chore: touch 1754699205
# chore: touch 1754699211
# chore: touch 1754699219
# chore: touch 1754699219
# chore: touch 1754699225
# chore: touch 1754699233
# chore: touch 1754699234
# chore: touch 1754699237
# chore: touch 1754699238
# chore: touch 1754699241
# chore: touch 1754699243
# chore: touch 1754699244
# chore: touch 1754699253
# chore: touch 1754699260
# chore: touch 1754699271
# chore: touch 1754699271
# chore: touch 1754699272
# chore: touch 1754699273
# chore: touch 1754699276
# chore: touch 1754699276
# chore: touch 1754699284
# chore: touch 1754699289
# chore: touch 1754699305
# chore: touch 1754699316
# chore: touch 1754699317
# chore: touch 1754699320
# chore: touch 1754699324
# chore: touch 1754699325
# chore: touch 1754699329
# chore: touch 1754699333
# chore: touch 1754699336
# chore: touch 1754699353
# chore: touch 1754699355
# chore: touch 1754699355
# chore: touch 1754699358
# chore: touch 1754699362
# chore: touch 1754699362
# chore: touch 1754699371
# chore: touch 1754699373
# chore: touch 1754699375
# chore: touch 1754699378
# chore: touch 1754699379
# chore: touch 1754699379
# chore: touch 1754699390
