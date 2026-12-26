const OFF = "#4a5a66";

function update(block, part) {
  const color = block.O ? "var(--accent)" : OFF;

  part.knob.move(block.O ? 100 : 0, 0);
  part.track.color(color);
  part.power.color(color);
  part.state.text(block.O ? "On" : "Off");
}

// The user touched the switch
function tap(name, block) {
  if (name == "switch") return block.O ? "Off" : "On";
}
