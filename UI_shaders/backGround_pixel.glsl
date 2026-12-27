const float radius = 16.0;
const float tension = 4.0;

uniform vec4
	u_color0, u_color1;
	
uniform bool
	u_editMode,
	u_midiMapMode;
	
uniform int
	u_gradientMode;



float sdSquircleBox(vec2 p, vec2 b, float r, float n){
	vec2 q = abs(p) - b + r;
	vec2 c = max(q, 0.0);
	float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
	return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

float circle;

out vec4 fragColor;
void main()
{

	vec2 size = TDPanelSize();
	vec2 pos  = TDPanelPos();
	float px  = TDPanelPixelSize();
	vec2 uv = TDPanelUV();
	
	vec2 coord = pos;
	vec2 halfSize = size / 2.0;
	float sqbox = sdSquircleBox(coord - halfSize, halfSize - 4.0, radius, tension);
	
	
	float gradient;
	switch(u_gradientMode){
	case 0: gradient = smoothstep(0.0, 1.0, uv.y); break;
	case 1: gradient = smoothstep(0.0, 1.0, uv.x); break;
	case 2: gradient = smoothstep(0.0, 1.0, abs(uv.x  - uv.y )); break;
	case 3: gradient = sqrt(exp(-abs(sqbox) * 0.1)); break;
	default: uv.y; break;
	}
	

		  //gradient = smoothstep(0.0, 0.5, 1.0 - abs(vUV.y * 2.0 - 1.0));
		  
		 // gradient = smoothstep(0.0, 1.0, vUV.x);
		  

	
	
	
	
	
	
	

	

	vec4 col = mix(u_color0, u_color1, gradient);


	
	

	if(u_editMode){
		float editModeEdge = exp(-abs(sqbox) * 0.11);
		col = mix(col, vec4(1,0,0,1), editModeEdge);
	}
	
	if(u_midiMapMode){
		float midiModeEdge = exp(-abs(sqbox) * 0.05);
		col = mix(col, vec4(0,1,0,1), midiModeEdge);
	}
	
	vec4 color = vec4(col.rgba * smoothstep(1.0, 0.0, sqbox));
	
//	TDDither(color);
		
	fragColor = TDOutputSwizzle(color);
}
