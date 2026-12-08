shader_type canvas_item;
// Haunt flash: threshold flicker + tearing on the image itself.
uniform float amount : hint_range(0.0, 1.0) = 0.0;
uniform float reveal : hint_range(0.0, 1.0) = 1.0;
float h(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void fragment() {
	vec2 uv = UV;
	float t = TIME;
	float band = floor(uv.y * 30.0);
	if (h(vec2(band, floor(t * 20.0))) < amount * 0.5) uv.x += (h(vec2(band, 9.0)) - 0.5) * 0.08 * amount;
	vec4 c = texture(TEXTURE, uv);
	float n = h(floor(uv * vec2(300.0, 170.0)) + floor(t * 15.0));
	float show = step(n, reveal * 1.05);
	float lum = dot(c.rgb, vec3(0.333));
	if (h(vec2(floor(t * 14.0), 1.0)) < amount * 0.3) c.rgb = vec3(1.0) - c.rgb * 0.9;   // negative frame
	c.a *= show;
	COLOR = c;
}
