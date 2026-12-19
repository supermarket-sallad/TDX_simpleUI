uniform vec4 
	u_linework,
	u_faded,
	u_highlight,
	u_accent;



uniform float u_val;
uniform float u_aspect;

out vec4 oFragColor;

void main()
{
	vec4 bodyColor = u_faded;
	vec4 linework = u_linework;
	vec4 trackColor = u_highlight;
	vec2 size = TDPanelSize();
	
	float knobSize = 0.45;
	knobSize = min(0.45 * (size.x / size.y), knobSize);
	
	vec2 uv = TDPanelUV();
	uv = (uv - 0.5) * vec2(u_aspect, 1.0);

	// Knob outline
	float d = (length(uv) - knobSize);
	float outline = smoothstep(fwidth(d), 0.0, abs(d) - 0.001);
	
	//knob body
	float knobBodySD = length(uv) - knobSize * 0.65;
	float knobBody = smoothstep(fwidth(d), 0.0, knobBodySD);

//indicator
	float angle = (u_val * 0.66666 - 0.33333) * 6.2831853;
	vec2 tip = vec2(sin(angle), cos(angle)) * knobSize * 0.5;

	float indicatorSD = length(uv - tip) - 0.05;
	float indicator = smoothstep(fwidth(indicatorSD), 0.0, indicatorSD);

// track
	float startAngle = -0.33333 * 6.2831853;
	float endAngle = (u_val * 0.66666 - 0.33333) * 6.2831853;
	
	float trackRadius = knobSize * 0.85;
	float trackWidth = 0.075;
	
	float pixelAngle = atan(uv.x, uv.y);
	
	float pixelProgress = mod(pixelAngle - startAngle + 6.2831853, 6.2831853);
	float currentProgress = u_val * 0.66666 * 6.2831853;
	
	float trackSD = abs(length(uv) - trackRadius) - trackWidth * 0.5;
	float trackMask = smoothstep(fwidth(trackSD), 0.0, trackSD);
	
	float fillMask = step(pixelProgress, currentProgress);
	
	float track = trackMask * fillMask;
	
	vec4 color;
	vec4 linecolor = linework * vec4(1, 1, 1, outline);
	vec4 bodcolor = vec4(1,1,1,knobBody) * bodyColor;
	vec4 trackcolor = vec4(1,1,1,track) * trackColor;
	vec4 indicatorcolor = vec4(1,1,1,indicator) * u_accent;
	
	color = mix(linecolor, bodcolor, bodcolor.w);
	color = mix(color, trackcolor, trackcolor.w);
	color = mix(color, indicatorcolor, indicatorcolor.w);
	
	oFragColor = color;
}
