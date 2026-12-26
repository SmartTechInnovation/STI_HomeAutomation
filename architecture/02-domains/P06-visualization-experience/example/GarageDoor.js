// Called when a value of the block changes. It returns what the card shows.
function update(block) {
    const position = block.values.Pos;
    return {
        doorY: -0.8 * position,
        moving: block.values.Mov,
        text: position === 0 ? "Closed" : position === 100 ? "Open" : position + " %"
    };
}

// Called only when a person touches the card. Only here can a widget send a command.
function event(name, block) {
    if (name === "tap") {
        command("Set", block.values.Pos === 0 ? 100 : 0);
    }
}
