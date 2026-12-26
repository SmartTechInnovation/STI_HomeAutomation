function update(block, part) {
  const moving = block.State == "Opening" || block.State == "Closing";

  // 0 % is closed, 100 % is open: the gate slides 170 to the right
  part.gate.move(1.7 * block.Position, 0);

  part.lamp.color(moving ? "#ff7a00" : "#8a8f92");
  part.lamp.blink(moving);
  part.state.text(moving
    ? block.State + " " + Math.round(block.Position) + " %"
    : block.State);

  part.open.dim(block.Position >= 100);
  part.stop.dim(!moving);
  part.close.dim(block.Position <= 0);
}

// The user touched a part of the picture
function tap(name, block) {
  if (name == "open")  return "Open";
  if (name == "stop")  return "Stop";
  if (name == "close") return "Close";
  if (name == "gate")  return block.Position > 50 ? "Close" : "Open";
}
