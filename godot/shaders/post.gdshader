shader_type canvas_item;
// Whole-screen finish: film grain, gate weave, exposure flicker, vignette,
// a cold breath-fog (ghost moments) and tape-glitch tearing.
uniform sampler2D screen_tex : hint_screen_texture, filter_linear;
uniform float grain : hint_range(0.0, 0.4) = 0.07;
uniform float vignette : hint_range(0.0, 2.0) = 0.9;
uniform float flicker : hint_range(0.0, 0.3) = 0.035;
uniform float cold : hint_range(0.0, 1.0) = 0.0;
uniform float glitch : hint_range(0.0, 1.0) = 0.0;
uniform float dim : hint_range(0.0, 1.0) = 0.0;
uniform float calm : hint_range(0.0, 1.0) = 0.0;   // the "reduce flashing" setting: softer tearing, no exposure flicker

float h(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
float n2(vec2 p) {
	vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f);
	return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	vec2 uv = SCREEN_UV;
	float t = TIME;
	// gate weave: sub-pixel drift like a projector
	uv += vec2(sin(t * 1.3) * 0.0006, cos(t * 0.9) * 0.0005);
	float gl = glitch * (1.0 - 0.75 * calm);
	// glitch: horizontal tearing bands + block displacement
	if (gl > 0.001) {
		float band = floor(uv.y * 48.0 + floor(t * 18.0) * 7.0);
		float r = h(vec2(band, floor(t * 24.0)));
		if (r < gl * 0.6) uv.x += (h(vec2(band, 3.0)) - 0.5) * 0.12 * gl;
		vec2 blk = floor(uv * vec2(16.0, 12.0));
		if (h(blk + floor(t * 12.0)) < gl * 0.08) uv += (vec2(h(blk), h(blk + 1.7)) - 0.5) * 0.05;
	}
	vec3 c = texture(screen_tex, uv).rgb;
	if (gl > 0.001) {   // monochrome ghosting rather than colour split (one-accent rule)
		vec3 c2 = texture(screen_tex, uv + vec2(0.006 * gl, 0.0)).rgb;
		c = max(c, c2 * 0.6);
		if (calm < 0.5 && h(vec2(floor(uv.y * 200.0), floor(t * 30.0))) < gl * 0.05) c = vec3(0.93, 0.91, 0.85);
	}
	// exposure flicker
	float fl = 1.0 + (n2(vec2(t * 9.0, 0.0)) - 0.5) * flicker * 2.0 * (1.0 - calm);
	c *= fl * (1.0 - dim);
	// cold breath fog: pale fog creeping in from the edges, breathing
	if (cold > 0.001) {
		vec2 q = (uv - 0.5) * vec2(1.33, 1.0);
		float edge = smoothstep(0.25, 0.75, length(q));
		float fog = n2(uv * 5.0 + vec2(t * 0.05, t * 0.03)) * 0.6 + n2(uv * 13.0 - t * 0.08) * 0.4;
		float breath = 0.75 + 0.25 * sin(t * 1.1);
		c = mix(c, vec3(0.86, 0.88, 0.90), clamp(edge * fog * cold * breath * 1.2, 0.0, 0.85));
		c = mix(c, vec3(dot(c, vec3(0.333))), cold * 0.5);
	}
	// vignette
	vec2 v = (SCREEN_UV - 0.5) * vec2(1.2, 1.0);
	c *= 1.0 - smoothstep(0.35, 0.95, length(v)) * 0.55 * vignette;
	// grain
	float g = h(SCREEN_UV * vec2(1013.0, 1201.0) + fract(t * 23.0) * 91.0) - 0.5;
	c += g * grain;
	// dust specks and hairline scratches (rare)
	float sp = h(floor(SCREEN_UV * vec2(420.0, 315.0)) + floor(t * 12.0));
	if (sp > 0.9993) c = mix(c, vec3(0.94, 0.92, 0.86), 0.7);
	float scr = h(vec2(floor(t * 6.0), 2.0));
	if (scr > 0.82 && abs(SCREEN_UV.x - h(vec2(floor(t * 6.0), 5.0))) < 0.0007) c *= 0.6;
	COLOR = vec4(c, 1.0);
}
