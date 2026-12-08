shader_type canvas_item;
// circular magnifier: everything outside the circle is dropped, an ink ring and a paper glint on the rim
uniform float ring = 0.035;
void fragment() {
	vec2 d = UV - vec2(0.5);
	float r = length(d) * 2.0;
	if (r > 1.0) { discard; }
	vec4 c = texture(TEXTURE, UV);
	c.rgb = mix(c.rgb, vec3(0.055, 0.05, 0.045), smoothstep(1.0 - ring * 2.0, 1.0 - ring, r));
	float glint = smoothstep(0.86, 0.9, r) * (1.0 - smoothstep(0.9, 0.94, r)) * smoothstep(0.2, 0.9, -d.x - d.y);
	c.rgb = mix(c.rgb, vec3(0.94, 0.91, 0.85), glint * 0.8);
	c.a = 1.0;
	COLOR = c;
}
