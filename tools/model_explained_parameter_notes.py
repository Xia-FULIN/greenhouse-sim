"""Editorial reading aids, explicitly separate from authoritative metadata."""
import re

MODULE_STEPS={
'data':['原始字段与时间','单位/权限核对','区间与缺测处理','合法模型输入'],
'geometry':['测得尺寸','面积/体积基准','控制体积装配','归一化与库存'],
'weather':['室外观测/预报','有效/可用时刻','时间窗与边界','温差/风/入射光'],
'controller':['目标与合法观测','规则/死区响应','请求动作','约束后命令'],
'constraints':['原始设备请求','权限/上下界','联锁与变化率','实际可执行请求'],
'windows':['开度命令','响应/速度限制','实际开度','共享气流计算'],
'screens':['双幕命令','位置变化','开缝/覆盖比例','光/热/空气交换'],
'heating':['供热请求/回读','阀门与管温','对流/长波热流','节点热量/能耗'],
'led':['激活命令','灯具响应','光子与热分配','PPFD/热/电量'],
'co2dose':['注入请求/回读','阀门响应','质量换算与边界','空气CO₂库存'],
'fog':['雾化供水请求','实际供水率','蒸发比例与潜热','空气水/水耗/冷却'],
'irrigation':['灌溉事件/时长','设备脉冲与流量','质量/面积换算','根区水库存'],
'ventilation':['窗面积/风/温差','风压与浮力','同一空气通量','热/水/CO₂搬运'],
'mixing':['上下空气差异','幕缝/材料交换','局部平均混合通量','两节点一减一加'],
'thermal':['各节点温度','对流/辐射/相变','定向热流边','热容量更新温度'],
'longwave':['表面绝对温度','发射率/交换因子','四次方温差','两表面的辐射热流'],
'shortwave':['太阳/LED入射','覆盖与双幕光学','冠层消光与吸收','作物光/各节点热'],
'psychro':['水库存/干空气量','含湿比与温度','饱和蒸气压换算','RH/VPD/相变条件'],
'transpiration':['吸收光/叶温/VPD','气孔与边界层阻力','蒸腾水质量流','根扣水/空气加水'],
'condensation':['表面温度/水汽','过饱和驱动力','凝结/再蒸发/排水','表面膜水/潜热'],
'root':['灌水/吸水输入','可用水与容量','越阈值排液','根水库存与限制'],
'growth':['光/CO₂/温度','响应函数与呼吸','简化生物量增量','生物量与LAI'],
'vanthoor':['光/CO₂/温度历史','同化进入缓冲池','果/叶/茎分配','呼吸/采收/LAI'],
'management':['密度/采收事件','事件权限与时间','库存扣除/面积变换','碳输出与冠层变化'],
'sensors':['实际物理状态','一阶响应/偏差','噪声与记录延迟','已可用读数'],
'estimation':['模型先验与P','合法观测/延迟','EKF/UKF测量更新','校正状态与单独账'],
'calibration':['固定模式与数据切分','灵敏度/受限搜索','验证与辨识诊断','参数候选/保留缺口'],
'kernel':['组件通量合同','单位/节点/方向检查','统一守恒求和','前向Euler更新'],
'runtime':['完整初态/配置','子步调度','累计与快照','下一状态/可恢复运行'],
'modes':['选择运行模式','规定观测和动作权限','各自反馈链','可解释的成绩类别'],
'validation':['冻结代码/配置/数据','不改动指标与基线','分层/跨时距检查','通过/失败/未验证'],
'resources':['设备定向资源率','面积/计数器语义','子步积分','水/电/热/CO₂累计'],
}
MODULE_LINKS={
'data':(['weather','sensors'],['modes','calibration']),
'geometry':(['data'],['thermal','ventilation','root']),
'weather':(['data'],['ventilation','shortwave','thermal']),
'controller':(['sensors','estimation'],['constraints']),
'constraints':(['controller'],['windows','heating','led']),
'windows':(['constraints'],['ventilation']),
'screens':(['constraints'],['mixing','shortwave','thermal']),
'heating':(['constraints'],['thermal','resources']),
'led':(['constraints'],['shortwave','thermal','resources']),
'co2dose':(['constraints'],['kernel','vanthoor','resources']),
'fog':(['constraints'],['psychro','thermal','resources']),
'irrigation':(['constraints','management'],['root','resources']),
'ventilation':(['windows','weather','geometry'],['kernel','psychro','vanthoor']),
'mixing':(['screens','thermal'],['kernel','psychro']),
'thermal':(['heating','shortwave','longwave'],['psychro','transpiration','kernel']),
'longwave':(['thermal','geometry'],['kernel']),
'shortwave':(['weather','screens','led'],['thermal','transpiration','vanthoor']),
'psychro':(['kernel','thermal'],['transpiration','condensation','sensors']),
'transpiration':(['shortwave','psychro','root'],['thermal','root','kernel']),
'condensation':(['thermal','psychro'],['kernel','resources']),
'root':(['irrigation','transpiration'],['vanthoor','kernel']),
'growth':(['shortwave','thermal','psychro'],['kernel','transpiration']),
'vanthoor':(['shortwave','thermal','root'],['management','kernel','transpiration']),
'management':(['data','vanthoor'],['root','vanthoor','resources']),
'sensors':(['kernel'],['controller','estimation']),
'estimation':(['sensors','runtime'],['controller','runtime']),
'calibration':(['data','validation'],['runtime']),
'kernel':(['thermal','root','vanthoor'],['runtime','sensors']),
'runtime':(['modes','kernel'],['sensors','validation']),
'modes':(['data'],['runtime','controller','estimation']),
'validation':(['runtime','data'],['calibration']),
'resources':(['heating','led','irrigation'],['validation']),
}

TOKENS=dict(x.split('=',1) for x in '''air=空气;indoor=棚内;top=顶部;outdoor=室外;glass=玻璃;canopy=冠层;floor=地面;soil=土壤;structure=结构;cover=覆盖层;envelope=围护;thermal=热;heating=供热;hydronic=水暖;pipe=管路;blackout=遮光;energy=能量;screen=幕;root=根;zone=区;water=水;co2=CO₂;led=LED;par=PAR;ppfd=光子通量密度;fruit=果实;leaf=叶;stem=茎;buffer=缓冲池;crop=作物;biomass=生物量;lai=叶面积指数;temperature=温度;humidity=湿度;pressure=气压;ventilation=通风;vent=通风口;windward=迎风;leeward=背风;roof=屋顶;side=侧面;wind=风;buoyancy=浮力;irrigation=灌溉;fogging=雾化;condensation=凝结;evaporation=蒸发;drainage=排液;transpiration=蒸腾;photosynthesis=光合作用;radiation=辐射;radiative=辐射;convection=对流;exchange=交换;conductance=导热系数;coupling=耦合;capacity=容量/热容;heat=热;specific=比;volumetric=体积;areal=面;density=密度;dry=干;mass=质量;volume=体积;area=面积;height=高度;width=宽度;depth=深度;diameter=直径;length=长度;optimum=适宜;day=白天;night=夜间;reference=参考;effective=有效;gross=总;observed=观测;simulated=模拟;default=默认;initial=初始;maximum=最大;minimum=最小;max=上限;min=下限;per=每;absorption=吸收;absorptance=吸收率;reflectance=反射率;transmission=透射率;transmittance=透射率;emissivity=发射率;fir=远红外;shortwave=短波;extinction=消光;incident=入射;capture=截获;fraction=比例;factor=因子;coefficient=系数;gain=增益;efficiency=效率;retention=保留;injection=注入;dosage=投加;delivery=输送;request=请求;activation=激活;opening=开度;position=位置;valve=阀门;supply=供给;flow=流;rate=速率;response=响应;time=时间;constant=常数;duration=时长;pulse=脉冲;remaining=剩余;phase=相位;saturation=饱和;limiter=限制器;reduction=削减;leakage=泄漏;velocity=速度;discharge=流出;insect=防虫;gravity=重力;boundary=边界;layer=层;resistance=阻力;stomatal=气孔;stom=气孔;vapor=水汽;psychrometric=湿度学;latent=潜;vaporization=汽化;film=液膜;maintenance=维持呼吸;growth=生长;relative=相对;sla=比叶面积;q10=温度每升10度倍率;carbon=碳;carbohydrate=碳水化合物;harvest=采收;smooth=平滑宽度;allocation=分配;activation_energy=活化能;deactivation=失活;entropy=熵;sum=累积;end=终点;field=田间持水;onset=起始;uptake=吸收;inventory=库存;mapping=映射;measurement=测量;variance=方差;delayed=延迟;bias=偏差;correction=校正;storage=蓄热;hidden=隐藏;priors=先验;perturbation=扰动;scale=缩放尺度;process=过程;internal=内部;step=步长;substep=子步;integrator=积分器;method=方法;horizon=时距;steps=步数;bounds=边界;limits=限制;setpoint=设定值;objective=目标;targets=目标值;weights=权重;safety=安全;action=动作;effects=作用;applied=施加;initialization=初始化;policy=策略;mode=模式;model=模型;parameters=参数;configuration=配置;topology=拓扑;source=来源;version=版本;status=状态;promotion=升级;evidence=证据;level=等级;prefer=优先;profile=曲线/配置;gate=门槛;by=按;state=状态;channels=通道;climate=气候;closure=闭合;sensitivity=灵敏度;ridge=岭惩罚;seed=随机种子;alpha=α;decay=衰减;theta=θ;prior=先验;low=下界;high=上界;standard=标准;input=输入;node=节点;fractions=分配比例;to=到;above=上方;from=由;opening_saturation=开度饱和;residual=残差;unresolved=未解释;control=控制;out=出;of=的;sequence=顺序;on=开启;off=关闭;natural=自然;sample=采样;interception=截获;carbohydrates=碳水化合物;stomata=气孔;apparent=表观;transport=输运;partial=部分;on_time=开启时间;available=可用;sum=累积;strength=强度;linear=线性;damping=阻尼;normalization=归一化'''.split(';'))

KEY_NOTES={
'thermal_capacity_j_m2_k':('等效热容量','控制升温/降温速度；同样净热流下，容量越大温度变化越慢。空气、玻璃、结构的热容不能混用。','ΔT=净热流×Δt/热容量'),
'envelope_heat_loss_w_m2_k':('围护等效散热系数','描述室内外温差带来的热损失，属于简化路径的等效值；可能与通风和蓄热混淆。','系数越大，同温差下外泄热流越大'),
'vent_height_m':('通风口有效高度','进入浮力气流公式。外部文献0.68m是参考场景值，不能据此认定AGC实际几何。','浮力项随高度增大；与窗面积、流量系数耦合'),
'discharge_coefficient':('窗流量系数','将理想窗流修正成实际气流；窗几何、幕/防虫网、风压必须共同核对。','系数越大，同边界下气流越大'),
'cover_transmission':('覆盖层透光率','决定覆盖层后还能进入多少入射光；须区别PAR、总短波和热路径。','透射增加通常使下游光增加；作用受双幕与冠层共同影响'),
'canopy_extinction_coefficient':('冠层消光系数','在Beer–Lambert结构中控制冠层吸光随LAI变化，文献范围不等于当前温室辨识。','吸收比例形如1−exp(−k×LAI)'),
'specific_leaf_area_m2_kg':('比叶面积','把叶干质量换成叶面积，反过来改变吸光、蒸腾与生长反馈。须核对mg与kg单位。','LAI=叶干质量×比叶面积'),
'sla_m2_mg':('按毫克计的比叶面积','Vanthoor叶碳/质量状态推得LAI的参数，不能与m²/kg字段直接同数值替换。','改变叶量到LAI的比例；不是独立验证的作物品种参数'),
'field_capacity_kg_m2':('根区持水阈值','高于该库存后出现候选排液；面积基准与容器数量决定实际意义。','阈值提高通常推迟排液；不等同于介电读数'),
'minimum_stomatal_resistance_s_m':('最小气孔阻力','给蒸腾阻力结构一个下限，再由光、VPD、温度和CO₂修正。','阻力增加通常降低同驱动力下蒸腾'),
'leaf_harvest_smooth_mg_m2':('叶采收平滑宽度','让阈值附近采收连续变化，缓解显式积分的硬切换；这是数值/结构选择。','需随步长核查非负碳池，不能只看平滑曲线'),
'internal_step_s':('内部积分步长','决定每次Euler推进多长时间。它是数值设置，不是温室实测物理常数。','减小步长通常降低离散误差，但提高运算成本'),
'measurement_variance_by_variable':('各观测变量误差方差','在状态估计中表达读数可信度，须区分℃²、ppm²等不同变量。','方差越大通常越少相信该观测；不能以拟合好看替代噪声证据'),
'out_of_sequence_policy':('迟到读数处理策略','规定迟到/乱序数据如何处理；需要可用时间记录。','影响信息权限与重放，不应把未来读数提前使用'),
}

def reading_name(name):
    text=re.sub(r'_(kg_m2_s_pa|kg_m2_s|kg_m3|kg_m2|kg_dry_air_ppm|j_m2_k|j_kg_k|w_m2_k|w_m2|m3_m2_s|m3_m2|umol_m2_s|mg_m2_s|mg_m2|m2_kg|m2_mg|s_inv|pct_per_s|ppm_s|m_s_k_066|s_m|j_mol_k|j_mol|m_s2|pa_k|kg|mg|m2|m3|ppm|pct|pa|c|k|s|m|wratio)(?=\.|$)','',name)
    return ' · '.join(TOKENS.get(t,t+'〔符号待释〕') for t in re.split(r'[_./]+',text) if t and t!='*')

def enrich_parameters(params):
    code_modules={p['name']:p['module'] for p in params if p.get('class_name')}
    for p in params:
        raw=p.get('raw');raw=raw if isinstance(raw,dict) else {}
        name=p['name'];leaf=name.rsplit('.',1)[-1]
        base_note=KEY_NOTES.get(name,KEY_NOTES.get(leaf))
        # Registry filenames describe reconciliation batches, not the physical
        # module of each row. Prefer the actual field's topic or source class.
        if p['kind'] in {'v1_registry','registered_definition','runtime_binding','metadata_binding'}:
            field=name+' '+str(raw.get('local_model_field',''))
            if re.search(r'root_zone|root_water|drainage|field_capacity',field):p['module']='root'
            elif re.search(r'fog|evaporation_fraction|water_supply_rate',field):p['module']='fog'
            elif re.search(r'irrigation',field):p['module']='irrigation'
            elif re.search(r'pipe|hydronic|heating_',field):p['module']='heating'
            elif re.search(r'led_',field):p['module']='led'
            elif re.search(r'ventilation_(response|max_opening|saturation_activation)|opening_rate|initial_opening',field):p['module']='windows'
            elif re.search(r'ventilation|vent_height|vent_area|discharge|wind_pressure|insect_screen|buoyancy|leakage',field):p['module']='ventilation'
            elif re.search(r'screen_(transmission|absorptance|extinction)|shortwave|par_energy_fraction|par_umol_per_j|cover_transmission',field):p['module']='shortwave'
            elif re.search(r'screen_(flow|air_exchange|material_airflow)|air_top_air_exchange',field):p['module']='mixing'
            elif re.search(r'screen_(max_rate|saturation_position)|initial_.*screen',field):p['module']='screens'
            elif re.search(r'condensation|film_|surface_water',field):p['module']='condensation'
            elif re.search(r'transpiration|stomatal|boundary_layer_resistance|vapor_resistance|temperature_resistance|radiation_resistance',field):p['module']='transpiration'
            elif re.search(r'emissivity|radiative_exchange',field):p['module']='longwave'
            elif re.search(r'capacity_j_m2_k|conductance_w_m2_k|thermal_storage|heat_loss',field):p['module']='thermal'
            elif re.search(r'floor_area|air_volume|area_m2|vent_height|geometry|pipe_length|pipe_diameter',field):p['module']='geometry'
            elif re.search(r'carbon|harvest|growth_rate|c_buffer|c_fruit|c_leaf|c_stem|sla_m2_mg|temperature_sum|j25_',field):p['module']='vanthoor'
            elif re.search(r'crop_|biomass|specific_leaf_area|photosynthesis',field):p['module']='growth'
            elif re.search(r'co2_injection|co2_dosage|delivery_kg|co2_actuator',field):p['module']='co2dose'
            elif name in code_modules:p['module']=code_modules[name]
        metadata=leaf in {'configuration_id','model_id','model_status','promotion_status','topology_id','source','source_version','parameter_source','evidence_level','mode','topology'}
        numerical=any(x in leaf for x in ('step','integrator','horizon','variance','sensitivity','perturbation','seed','ridge','alpha','theta','out_of_sequence'))
        state=leaf.startswith(('initial_','default_','hidden_temperature','top_air_')) and not leaf.endswith('volume_m3_m2')
        p['field_category']='版本/结构/权限说明' if metadata else '数值/辨识/观测配置' if numerical else '初态或状态假设' if state else '物理/设备/控制参数（按用途核对）'
        p['reading_name']=base_note[0] if base_note else reading_name(name)
        p['reading_label_status']='人工解释' if base_note else '按字段词语拆解；精确含义以原始记录/类上下文为准'
        p['meaning']=base_note[1] if base_note else '属于'+p['field_category']+'。同名字段在不同模型路径中可能作用不同；不能只凭名字把它们当成同一个已测物理量。'
        p['response_guide']=base_note[2] if base_note else '精确作用见本模块中文原理和冻结公式；没有独立扰动试验时，不登记定量敏感度。'
        p['design_evidence']=raw.get('candidate_seed_policy',raw.get('parameter_rationale',raw.get('value_source',raw.get('source',p.get('evidence','来源未登记')))))
        p['identifiability']=raw.get('identifiability_status',raw.get('identifiability','未由该条目证明；请查校准/辨识记录'))
        p['area_basis']=raw.get('area_basis',raw.get('area_basis_rationale','该条目未显式登记面积基准；按路径核对'))
        p['reference_values']=raw.get('reference_values',raw.get('reference_value','未登记'))
        p['default_allowed']=raw.get('agc_default_allowed',raw.get('default_allowed','该条目未声明AGC默认权限'))
