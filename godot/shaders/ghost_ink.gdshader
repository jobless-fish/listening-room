shader_type canvas_item;
// 3.6: a typed line appears left to right, then runs off the paper as if the ink were water
uniform float reveal = 0.0;      // 0..1 across [x0, x1]
uniform float x0 = 0.0;
uniform float x1 = 1.0;
uniform float dissolve = 0.0;    // 0..1
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
	vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
void fragment() {
	// drip: sample from above as it dissolves, so the strokes smear downward
	float n = noise(UV * vec2(180.0, 40.0));
	vec2 uv = UV - vec2(0.0, dissolve * 0.035 * n);
	vec4 c = texture(TEXTURE, uv);
	float shown = step((UV.x - x0) / max(x1 - x0, 1e-4), reveal);
	float gone = smoothstep(dissolve - 0.08, dissolve + 0.08, n * 0.85 + 0.1 * (1.0 - (uv.y - UV.y) * 20.0));
	c.a *= shown * mix(1.0, gone, step(0.001, dissolve));
	COLOR = c;
}
