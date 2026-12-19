uniform float 
	u_val;

uniform vec3
	u_primary,
	u_accent;
out vec4 oFragColor;

void main(){
	vec2 uv = TDPanelUV();
	float val = min(u_val + TDPanelInside() * 0.2, 1);
	
	uv = abs(uv * 2.0 - 1.0);
	float s = max(uv.x, uv.y) - 0.5;
	s = mix(max(uv.x - 0.5, uv.y - fwidth(uv.y)), s, val);

	float t = smoothstep(fwidth(s), -fwidth(s), s);
	vec4 color = vec4(u_accent,t * (val * 0.8 + 0.2));
	oFragColor = TDOutputSwizzle(color);
}

