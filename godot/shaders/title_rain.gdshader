shader_type canvas_item;
// Thin slanted rain over everything, and specks where it hits the lake (below the waterline).
uniform float waterline = 0.61;
uniform float density : hint_range(0.0, 1.0) = 0.55;

float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }

void fragment() {
	vec2 uv = UV;
	float a = 0.0;
	for (int layer = 0; layer < 3; layer++) {
		float L = float(layer);
		float cols = 90.0 + L * 70.0;
		vec2 p = vec2(uv.x + uv.y * 0.12, uv.y);
		float col = floor(p.x * cols);
		float speed = 1.6 + L * 0.7 + hash(vec2(col, L)) * 0.6;
		float y = fract(p.y * (1.2 + L * 0.4) - TIME * speed + hash(vec2(col, L + 7.0)));
		float on = step(1.0 - density * 0.5, hash(vec2(col, L + 3.0)));
		float xin = abs(fract(p.x * cols) - 0.5);
		float streak = smoothstep(0.12, 0.0, y) * step(xin, 0.06);
		a += streak * on * (0.22 - L * 0.05);
	}
	// splashes on the water
	if (uv.y > waterline && uv.x > 0.3) {
		vec2 q = vec2(uv.x * 220.0, uv.y * 140.0);
		vec2 g = floor(q);
		vec2 f = fract(q);
		float t = floor(TIME * 10.0);
		float s = step(0.992, hash(g + vec2(t, t * 1.3)));
		float dash = step(abs(f.x - 0.5), 0.3) * step(f.y, 0.18);
		a += s * dash * 0.55 * (1.0 - (uv.y - waterline) / (1.0 - waterline));
	}
	COLOR = vec4(vec3(0.937, 0.914, 0.847), a);
}
