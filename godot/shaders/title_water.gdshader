shader_type canvas_item;
// The lake: the house seen upside down, shivering, broken into ink strokes, fading into the dark.
// UV.y = 0 is the waterline. ghost_tex is the same house with the sisters at the windows.
uniform sampler2D ghost_tex : filter_linear;
uniform float ghost : hint_range(0.0, 1.0) = 0.0;
uniform float pulse : hint_range(0.0, 1.0) = 0.0;   // a ring of ripples after the click and water
uniform float squash = 1.0;                          // how much of the house the water shows

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }

void fragment() {
	float d = UV.y;
	vec2 uv = vec2(UV.x, 1.0 - d * squash);
	float t = TIME;
	float w = sin(d * 160.0 - t * 2.2) * 0.0035 * (0.4 + d * 1.6)
			+ sin(d * 41.0 + t * 0.8 + UV.x * 3.0) * 0.006 * d;
	w += pulse * sin(d * 70.0 - t * 14.0) * 0.012 * (1.0 - d);
	uv.x += w;
	vec4 c = mix(texture(TEXTURE, uv), texture(ghost_tex, uv), ghost);
	// horizontal ink strokes: the reflection breaks into lines the further it goes
	float row = floor(d * 230.0);
	float stroke = step(0.28 + 0.4 * d, fract(UV.x * (3.0 + hash(vec2(row, 1.0)) * 5.0) + hash(vec2(row, 2.0)) + t * 0.02 * (hash(vec2(row, 3.0)) - 0.5)));
	float keep = mix(1.0, stroke, smoothstep(0.02, 0.5, d) * (1.0 - ghost * 0.75));
	float fade = mix(pow(1.0 - d, 1.7), pow(1.0 - d, 0.9), ghost);
	vec3 col = c.rgb * mix(0.62, 0.42, d) * (1.0 + ghost * 0.7);
	// red survives the water better than paper does
	float red = step(0.5, c.r - c.g);
	col = mix(col, c.rgb * 0.9, red * (1.0 - d * 0.5));
	COLOR = vec4(col, c.a * fade * keep);
}
