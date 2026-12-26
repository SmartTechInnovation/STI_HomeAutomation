function update(block, part) {
  const range = block.Max - block.Min;
  const percent = 100 * (block.Value - block.Min) / range;

  part.needle.rotate(-135 + 2.7 * percent, 160, 140);
  part.value.progress(percent);
  part.value.color(block.Value >= block.High ? "var(--alarm)"
                                             : "var(--accent)");
  part.number.text(block.Value.toFixed(1));
  part.unit.text(block.Unit);

  // The scale is drawn by code, from Min and Max
  part.scale.clear();
  for (let i = 0; i <= 5; i++) {
    const a = (-135 + 54 * i) * Math.PI / 180;
    const x = Math.sin(a), y = -Math.cos(a);
    part.scale.line(160 + 78 * x, 140 + 78 * y,
                    160 + 88 * x, 140 + 88 * y);
    part.scale.label(160 + 124 * x, 145 + 122 * y,
                     Math.round(block.Min + range * i / 5));
  }
}
