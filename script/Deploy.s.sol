// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Script, console} from "forge-std/Script.sol";
import {SealedLevy} from "../contracts/SealedLevy.sol";

/// @notice Deploy SealedLevy to BNB Smart Chain testnet (chainId 97).
/// @dev The auditor address comes from the AUDITOR_ADDRESS env var. The deployer key is
///      supplied by Foundry at broadcast time (interactive / keystore / hardware wallet);
///      it is never read from this repo and must never be committed. See DEPLOY.md.
contract DeploySealedLevy is Script {
    function run() external returns (SealedLevy levy) {
        require(block.chainid == 97, "Deploy only to BSC testnet (chainId 97)");
        address auditor = vm.envAddress("AUDITOR_ADDRESS");
        require(auditor != address(0), "AUDITOR_ADDRESS is zero address");

        vm.startBroadcast();
        levy = new SealedLevy(auditor);
        vm.stopBroadcast();

        console.log("SealedLevy deployed:", address(levy));
        console.log("Auditor:", auditor);
        console.log("ChainId:", block.chainid);
    }
}
