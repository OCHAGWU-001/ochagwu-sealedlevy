// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {externalEuint32} from "encrypted-types/EncryptedTypes.sol";
import {TestFhevm} from "@fhevm/forge/TestFhevm.sol";
import {SealedLevy} from "../contracts/SealedLevy.sol";

/// @notice FHEVM cleartext-stack tests (chainId 31337). These prove the encrypted flow
///         end-to-end locally: encrypt -> payLevy -> ACL-gated decrypt.
///         They are NOT a BSC testnet deployment proof; see DEPLOY.md for that step.
contract SealedLevyTest is TestFhevm {
    SealedLevy internal levy;
    address internal auditor;
    uint256 internal auditorKey;
    address internal alice;
    uint256 internal aliceKey;
    address internal bob;

    function setUp() public override {
        super.setUp();
        (auditor, auditorKey) = makeAddrAndKey("auditor");
        (alice, aliceKey) = makeAddrAndKey("alice");
        bob = makeAddr("bob");
        levy = new SealedLevy(auditor);
    }

    function _pay(address payer, uint32 amount) internal {
        (externalEuint32 v, bytes memory proof) = encryptUint32(amount, address(levy), payer);
        vm.prank(payer);
        levy.payLevy(v, proof);
    }

    function test_payLevy_marksPaidAndCounts() public {
        _pay(alice, 40);
        assertTrue(levy.hasPaid(alice));
        assertFalse(levy.hasPaid(bob));
        assertEq(levy.paidCount(), 1);
    }

    function test_auditorDecryptsEncryptedTotal() public {
        _pay(alice, 40);
        _pay(bob, 25);
        assertEq(levy.paidCount(), 2);
        // Selective disclosure: only the auditor was granted the total handle.
        assertEq(decrypt(levy.totalPaid(), address(levy), auditorKey), 65);
    }

    function test_payerDecryptsOwnAmount() public {
        _pay(alice, 40);
        vm.prank(alice);
        assertEq(decrypt(levy.myAmount(), address(levy), aliceKey), 40);
    }

    function test_doublePayReverts() public {
        _pay(alice, 40);
        (externalEuint32 v, bytes memory proof) = encryptUint32(40, address(levy), alice);
        vm.prank(alice);
        vm.expectRevert(bytes("already paid"));
        levy.payLevy(v, proof);
    }

    function test_zeroAuditorReverts() public {
        vm.expectRevert(bytes("auditor is zero address"));
        new SealedLevy(address(0));
    }

    function test_onlyOwnerRotatesAuditor() public {
        address newAuditor = makeAddr("newAuditor");
        vm.prank(alice);
        vm.expectRevert(bytes("only owner"));
        levy.rotateAuditor(newAuditor);
        levy.rotateAuditor(newAuditor);
        assertEq(levy.auditor(), newAuditor);
    }
}
