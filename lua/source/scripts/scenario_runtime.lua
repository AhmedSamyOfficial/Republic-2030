-- Deterministic scenario scheduler for Lua/Luau.
local ScenarioRuntime = {}
ScenarioRuntime.__index = ScenarioRuntime

function ScenarioRuntime.new(game, events)
    return setmetatable({ game = game, events = events or {}, seen = {} }, ScenarioRuntime)
end

function ScenarioRuntime:availableEvents()
    local result = {}
    for _, event in ipairs(self.events) do
        local trigger = event.trigger or {}
        local tagMatches = true
        if trigger.requires_any_tag and trigger.requires_any_tag ~= "" then
            tagMatches = false
            for _, tag in ipairs(self.game.tags or {}) do
                if tag == trigger.requires_any_tag then tagMatches = true end
            end
        end
        if self.game.turn >= (trigger.turn_min or 1)
            and self.game.stability <= (trigger.stability_below or 100)
            and tagMatches
            and not self.seen[event.event_id] then
            table.insert(result, event)
        end
    end
    return result
end

function ScenarioRuntime:choose(eventId, choiceId)
    for _, event in ipairs(self.events) do
        if event.event_id == eventId then
            for _, choice in ipairs(event.choices or {}) do
                if choice.id == choiceId then
                    self.seen[eventId] = true
                    for effect, amount in pairs(choice.effects or {}) do
                        if self.game[effect] ~= nil then
                            self.game[effect] = self.game[effect] + amount
                        end
                    end
                    return true
                end
            end
        end
    end
    return false
end

return ScenarioRuntime
