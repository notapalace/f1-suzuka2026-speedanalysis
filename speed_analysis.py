import matplotlib.pyplot as plt
plt.style.use('dark_background')
fig, ax1 = plt.subplots(figsize=(10, 7)) #lenght, width

#Data during race
distance = [0, 58.07, 116.14, 174.21, 232.28, 290.35]
drivers_data = {
    'Antonelli': [[0, 218.4, 221.8, 120.2, 224.1, 226.2], '#27F4D2', '-'],
    'Piastri': [[0, 220.1, 220.5, 118.5, 228.8, 224.8], '#FF8000', '-'],
    'Leclerc': [[0, 219.2, 220.4, 119.5, 223.5, 225.4], '#EF1A2D', '--'],
    'Russell': [[0, 218.8, 221.0, 119.8, 224.2, 225.9], '#27F4D2', ':'],
    'Norris': [[0, 219.5, 219.8, 118.2, 221.4, 223.1], '#FF8000', ':'],
}

#Figure (for bigger plot)
for driver, details in drivers_data.items():
    ax1.plot(distance, details[0], label=driver, color=details[1], linestyle=details[2], linewidth=2, marker='o', markersize=3)

#Plotting
ax1.set_xticks(distance)
ax1.set_xticklabels(['L0', 'L10', 'L20', 'L30', 'L40', 'L50'])

ax1.grid(True, which='both', linestyle='--', linewidth=0.5, color='white', alpha=0.5)
ax1.set_ylabel('Speed (km/h)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Distance (km)', fontsize=12, fontweight='bold')
ax1.set_title('Suzuka GP 2026: Speed Analysis',fontsize=14, fontweight='bold' )

ax1.legend()
ax1.grid(color='gray', linestyle='--', alpha=0.3)
ax1.set_facecolor('#121212')

#Annotiate for safety car
ax1.axvspan(116.14, 174.21, color='yellow', alpha=0.1,  label='Safety Car')
ax1.text(145, 140, 'SAFETY CAR', color='yellow', fontsize=9, ha='center',fontweight='bold')

#Annotiate for finish line
ax1.axvspan(290.35, 350, color='red', alpha=0.3,  label='Finish Line')
ax1.text(320, 140, 'FINISH LINE', color='red', fontsize=9, ha='center', fontweight='bold')

#For smaller plot
plt.subplots_adjust(bottom=0.3, top=0.9)
ax_zoom = fig.add_axes([0.60, 0.35, 0.25, 0.25])
for driver, details in drivers_data.items():
    ax_zoom.plot(distance, details[0], color=details[1], linestyle=details[2])

ax_zoom.set_xlim(220, 290.35)
ax_zoom.set_ylim(220, 226.2)
ax_zoom.set_title('L40 and L50', fontsize=8, fontweight='bold')

#Summary
columns = ('Driver', 'Team', 'Gap to P1', 'Avg Speed')
drivers_cell = [
    ['Antonelli', 'Mercedes', '-', '221.5 km/h'],
    ['Piastri', 'McLaren', '+13.722s', '219.8 km/h'],
    ['Leclerc', 'Ferrari', '+15.270s', '219.6 km/h'],
    ['Russell', 'Mercedes', '+15.754s', '220.1 km/h'],
    ['Norris', 'McLaren', '+23.479s', '218.4 km/h']
]
the_table = ax1.table(cellText=drivers_cell, 
                      colLabels=columns, 
                      loc='bottom', 
                      bbox=[0, -0.50, 1.0, 0.3])
ax1.text(170, -55, 'Summary of the Suzuka GP 2026 Race', 
         color='white', fontsize=10, ha='center', fontweight='bold')

the_table.auto_set_font_size(False)
the_table.set_fontsize(8)
for (row, col), cell in the_table.get_celld().items():
    cell.set_facecolor('#121212')
    cell.set_edgecolor('gray')
    cell.get_text().set_color('white')
    cell.get_text().set_horizontalalignment('center')

    if row == 0 or col == 0:
        cell.get_text().set_fontweight('bold')
        cell.set_facecolor('#1f1f1f')
    else:
        cell.get_text().set_fontweight('normal')

#Endment
plt.show()


