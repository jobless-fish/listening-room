shader_type canvas_item;
// Ink-bleed transition: black spreads through paper-fibre noise.
uniform float progress : hint_range(0.0, 1.0) = 0.0;
uniform sampler2D noise_tex : repeat_enable;
uniform float softness = 0.08;
void fragment() {
	float n = texture(noise_tex, UV * vec2(1.33, 1.0)).r;
	n = n * 0.75 + (1.0 - abs(UV.y - 0.5) * 2.0) * 0.0 + UV.x * 0.25;
	float a = smoothstep(n - softness, n, progress * (1.0 + softness * 2.0) - softness);
	COLOR = vec4(0.055, 0.05, 0.045, a);
}
