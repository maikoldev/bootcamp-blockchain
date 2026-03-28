// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

contract RealEstateToken is ERC20, Ownable {

    uint256 public constant INTEREST_RATE = 5; // 5% anual
    uint256 public constant BUYBACK_BONUS = 3; // 3% recompra
    uint256 public constant DURATION = 10 * 365 days;

    uint256 public startTime;
    uint256 public maturityTime;

    mapping(address => uint256) public lastClaim;
    mapping(address => uint256) public claimedInterest;

    constructor(uint256 initialSupply) ERC20("RealEstate Token", "RET") {
        _mint(msg.sender, initialSupply);
        startTime = block.timestamp;
        maturityTime = block.timestamp + DURATION;
    }

    // -------------------------
    // Cálculo de interés
    // -------------------------
    function calculateInterest(address investor) public view returns (uint256) {
        uint256 balance = balanceOf(investor);
        if (balance == 0) return 0;

        uint256 last = lastClaim[investor];
        if (last == 0) {
            last = startTime;
        }

        uint256 timeElapsed = block.timestamp - last;

        // Interés simple proporcional al tiempo
        uint256 yearlyInterest = (balance * INTEREST_RATE) / 100;
        uint256 interest = (yearlyInterest * timeElapsed) / 365 days;

        return interest;
    }

    // -------------------------
    // Reclamar intereses
    // -------------------------
    function claimInterest() external {
        uint256 interest = calculateInterest(msg.sender);
        require(interest > 0, "No interest available");

        lastClaim[msg.sender] = block.timestamp;
        claimedInterest[msg.sender] += interest;

        payable(msg.sender).transfer(interest);
    }

    // -------------------------
    // Depositar fondos (para pagar intereses)
    // -------------------------
    receive() external payable {}

    // -------------------------
    // Recompra de tokens (por el owner)
    // -------------------------
    function buyback(address investor) external onlyOwner {
        uint256 balance = balanceOf(investor);
        require(balance > 0, "No tokens");

        uint256 payout = balance + ((balance * BUYBACK_BONUS) / 100);

        _burn(investor, balance);

        payable(investor).transfer(payout);
    }

    // -------------------------
    // Redención al vencimiento
    // -------------------------
    function redeem() external {
        require(block.timestamp >= maturityTime, "Not matured");

        uint256 balance = balanceOf(msg.sender);
        require(balance > 0, "No tokens");

        _burn(msg.sender, balance);

        payable(msg.sender).transfer(balance);
    }
}