// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {FHE, euint32, externalEuint32} from "@fhevm/solidity/lib/FHE.sol";
import {ZamaMultiChainConfig} from "@fhevm/solidity/config/ZamaConfig.sol";

/// @title SealedLevy — confidential compound levies & payroll (Zama FHE)
/// @author Isaac Ochagwu Ijachi
/// @notice Each payer submits an encrypted amount (`euint32`). The contract adds it to an
///         encrypted running total without ever seeing the plaintext, so neighbours /
///         colleagues can verify *that* someone paid (public flag + count) without learning
///         *how much* they paid.
/// @dev Privacy model:
///      - Encrypted: every individual amount and the running total.
///      - Public: payer address, paid flag, paid count, timing, this contract's address.
///      - Decryption (Zama ACL): the payer can decrypt their own amount; the named
///        auditor can decrypt each amount and the total (selective disclosure).
///        Nobody else is granted access. Amounts are never made publicly decryptable.
///      - Target network: BNB Smart Chain testnet (chainId 97) via ZamaMultiChainConfig,
///        which also covers BSC mainnet (56) when the Zama Protocol goes live there.
///      - This contract records levies; it does not custody funds. Settlement (e.g. a
///        confidential cUSDT transfer) is a separate step, so no money is held here.
contract SealedLevy is ZamaMultiChainConfig {
    address public owner;
    address public auditor;

    euint32 private _totalPaid;
    uint256 public paidCount;

    mapping(address => bool) public hasPaid;
    mapping(address => euint32) private _myAmount;

    /// @notice Emitted when a levy is recorded. Deliberately carries no amount.
    event LevyPaid(address indexed payer, uint256 paidCount);
    event AuditorRotated(address indexed previousAuditor, address indexed newAuditor);

    constructor(address _auditor) {
        require(_auditor != address(0), "auditor is zero address");
        owner = msg.sender;
        auditor = _auditor;
    }

    /// @notice Record your levy. `encAmount` is encrypted client-side with the Zama SDK
    ///         for this contract and your address; `proof` is the input proof.
    /// @dev One recorded levy per address per deployment (one levy round). Deploy a fresh
    ///      contract per round, or extend with a round id — see docs/ARCHITECTURE.md.
    function payLevy(externalEuint32 encAmount, bytes calldata proof) external {
        require(!hasPaid[msg.sender], "already paid");

        euint32 amount = FHE.fromExternal(encAmount, proof);
        _myAmount[msg.sender] = amount;
        _totalPaid = FHE.add(_totalPaid, amount);

        // ACL: contract keeps using both handles; payer reads own amount;
        // auditor selectively reads each amount and the encrypted total.
        FHE.allowThis(amount);
        FHE.allowThis(_totalPaid);
        FHE.allow(amount, msg.sender);
        FHE.allow(amount, auditor);
        FHE.allow(_totalPaid, auditor);

        hasPaid[msg.sender] = true;
        paidCount += 1;
        emit LevyPaid(msg.sender, paidCount);
    }

    /// @notice Your own encrypted amount handle (decryptable only by you and the auditor).
    function myAmount() external view returns (euint32) {
        return _myAmount[msg.sender];
    }

    /// @notice Encrypted running total handle (decryptable only by the auditor).
    function totalPaid() external view returns (euint32) {
        return _totalPaid;
    }

    /// @notice Rotate the auditor for future payments. Note: ACL grants already given to
    ///         the previous auditor are not revoked by rotation — choose the auditor
    ///         carefully at deployment.
    function rotateAuditor(address newAuditor) external {
        require(msg.sender == owner, "only owner");
        require(newAuditor != address(0), "auditor is zero address");
        emit AuditorRotated(auditor, newAuditor);
        auditor = newAuditor;
    }
}
