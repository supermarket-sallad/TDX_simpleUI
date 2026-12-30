uniform float
	u_val;
	
uniform vec4
	u_linework,
	u_sliderColor;


out vec4 oFragColor;
void main()
{
	const float squircle  = 2.0; 
	const float linewidth = 1.0;


	float ppx  = TDPanelPixelSize();
	vec2  pos  = TDPanelPos()  / ppx;
	vec2  size = TDPanelSize() / ppx;

	float filled = clamp(u_val * size.x - pos.x + 0.5, 0.0, 1.0);
	

	float trackShape = smoothstep(1.0, 0.0, abs(pos.y - size.y / 2.0));



	vec4  lineColor = vec4(1,1,1, filled) * u_sliderColor;
	
	vec4 track = vec4(1,1,1 ,trackShape) * u_linework;


	vec2 uv = TDPanelUV();
	

	float trackFill =  filled * smoothstep(1.0, 0.0, abs(pos.y - size.y / 2.0) - 3.0 / ppx);
	
	


	vec4 fillColor = u_sliderColor * vec4(1,1,1, trackFill);


	
	vec4 color = mix(track, fillColor, fillColor.w);
	
	oFragColor = TDOutputSwizzle(color);
}

