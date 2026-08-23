-- Republic 2030 Lua/Luau gameplay layer.
-- This module is deterministic and deliberately independent from rendering.
local Game = {}
Game.__index = Game

local function clamp(value, low, high)
    if value < low then return low end
    if value > high then return high end
    return value
end

function Game.new(countryIso3)
    return setmetatable({
        countryIso3 = countryIso3 or "EGY",
        turn = 1,
        treasury = 100,
        stability = 60,
        legitimacy = 55,
        foodSecurity = 65,
        decisions = {},
    }, Game)
end

function Game:applyDecision(decisionId)
    if decisionId == "protect_food_reserve" then
        self.treasury = clamp(self.treasury - 12, 0, 1000)
        self.foodSecurity = clamp(self.foodSecurity + 8, 0, 100)
        self.legitimacy = clamp(self.legitimacy + 2, 0, 100)
    elseif decisionId == "emergency_austerity" then
        self.treasury = clamp(self.treasury + 18, 0, 1000)
        self.stability = clamp(self.stability - 8, 0, 100)
        self.legitimacy = clamp(self.legitimacy - 5, 0, 100)
    elseif decisionId == "regional_guarantees" then
        self.treasury = clamp(self.treasury - 6, 0, 1000)
        self.legitimacy = clamp(self.legitimacy + 3, 0, 100)
    else
        return false, "unknown_decision"
    end
    table.insert(self.decisions, decisionId)
    return true, nil
end

function Game:advanceTurn()
    self.turn = self.turn + 1
    self.treasury = clamp(self.treasury + 5, 0, 1000)
    if self.foodSecurity < 40 then
        self.stability = clamp(self.stability - 3, 0, 100)
    end
    if self.stability >= 60 then
        self.legitimacy = clamp(self.legitimacy + 1, 0, 100)
    else
        self.legitimacy = clamp(self.legitimacy - 1, 0, 100)
    end
end

function Game:summary()
    return {
        countryIso3 = self.countryIso3,
        turn = self.turn,
        treasury = self.treasury,
        stability = self.stability,
        legitimacy = self.legitimacy,
        foodSecurity = self.foodSecurity,
    }
end

return Game
