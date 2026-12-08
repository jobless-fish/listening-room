shader_type canvas_item;
// Retro look: ordered dither + color banding + scanlines + tape grain.
// Applied to the SubViewportContainer, so one "pixel" here is one low-res pixel.

uniform float levels : hint_range(2.0, 32.0) = 12.0;
uniform float dither_strength : hint_range(0.0, 1.0) = 0.6;
uniform float scanline_strength : hint_range(0.0, 1.0) = 0.12;
uniform float grain_strength : hint_range(0.0, 0.3) = 0.035;

const float BAYER[16] = float[16](
	0.0, 8.0, 2.0, 10.0,
	12.0, 4.0, 14.0, 6.0,
	3.0, 11.0, 1.0, 9.0,
	15.0, 7.0, 13.0, 5.0
);

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	vec2 px = floor(UV / TEXTURE_PIXEL_SIZE);
	int ix = int(mod(px.x, 4.0));
	int iy = int(mod(px.y, 4.0));
	float threshold = BAYER[iy * 4 + ix] / 16.0 - 0.5;

	vec3 col = c.rgb + threshold * dither_strength / levels;
	col = floor(col * levels + 0.5) / levels;

	col *= 1.0 - scanline_strength * step(1.0, mod(px.y, 2.0));
	col += (hash(px + floor(TIME * 12.0)) - 0.5) * grain_strength;

	COLOR = vec4(col, c.a);
}
