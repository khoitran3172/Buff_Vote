from playwright.sync_api import sync_playwright
import time
import re
import subprocess
import threading
from datetime import datetime

def get_email_from_clipboard():
    """Get email from clipboard using PowerShell"""
    try:
        result = subprocess.run(
            ['powershell', '-Command', 'Get-Clipboard'],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.stdout.strip()
    except:
        return None

def copy_email_to_clipboard(page):
    """Click the copy button to copy email to clipboard"""
    try:
        copy_button = page.locator("button[title='Click To Copy!']")
        if copy_button.is_visible():
            copy_button.click()
            time.sleep(1)
            email = get_email_from_clipboard()
            if email:
                return email
    except Exception as e:
        pass
    return None

def get_temporary_email(page):
    """Get temporary email by clicking copy button"""
    try:
        page.goto("https://10minutemail.one/", timeout=60000)  # Increase timeout to 60s
        page.wait_for_load_state("domcontentloaded")
        time.sleep(3)  # Wait a bit longer
        
        # Try to get email directly from input field (more reliable in headless)
        try:
            email_element = page.locator("#fe_text")
            email_element.wait_for(state="visible", timeout=10000)
            if email_element.is_visible():
                email = email_element.input_value()
                if email:
                    return email, None
        except Exception as e:
            pass
        
        # Fallback: Try clipboard method
        email = copy_email_to_clipboard(page)
        if email:
            return email, None
            
        return None, "Email field not found or empty"
                
    except Exception as e:
        return None, f"Failed to get email: {str(e)}"
    
    return None, "Unknown error getting email"

def create_account_and_vote():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            channel="chrome"
        )
        
        email_page = browser.new_page()
        signup_page = browser.new_page()
        
        try:
            # 1. Get temporary email from 10minutemail.one (keep this page open)
            email, error = get_temporary_email(email_page)
            
            if not email:
                return False, error or "Failed to retrieve email"
            
            # 2. Go to bstageplus.com/my
            signup_page.goto("https://bstageplus.com/my")
            signup_page.wait_for_load_state("networkidle")
            time.sleep(2)
            
            # Accept all cookies if button appears
            try:
                accept_button = signup_page.locator("div.Button_textContent__XfuYn:has-text('Allow all cookies')")
                if accept_button.is_visible():
                    accept_button.click()
                    time.sleep(1)
            except:
                pass
            
            # 3. Click "Log In" button
            login_button = signup_page.locator("div.MyMenuProfile_login__R8jN8:has-text('Log In')")
            if login_button.is_visible():
                login_button.click()
                signup_page.wait_for_load_state("networkidle", timeout=10000)
                time.sleep(2)
            else:
                return False, "'Log In' button not visible"
            
            # 4. Fill in email
            signup_page.fill("input[name='email']", email)
            time.sleep(1)
            
            # 5. Click "Tiếp tục" button
            try:
                button = signup_page.locator("button[type='submit']:has-text('Tiếp tục')")
                if button.is_visible():
                    button.click()
                    signup_page.wait_for_load_state("networkidle", timeout=10000)
            except Exception as e:
                pass
            
            time.sleep(2)
            
            # 6. Click "Đăng ký ngay" (Sign up now) button
            try:
                signup_button = signup_page.locator("button:has-text('Đăng ký ngay')")
                if signup_button.is_visible():
                    signup_button.click()
                    signup_page.wait_for_load_state("networkidle", timeout=10000)
            except Exception as e:
                pass
            
            # 7. Check verification code on email page (keep it open)
            verification_code = None
            for attempt in range(30):  # Wait up to 5 minutes (30 * 10s)
                try:
                    email_page.reload(timeout=60000)
                    time.sleep(10)  # Wait between checks
                    
                    # Look for the specific email with subject about verification
                    try:
                        # Click on the email with title "Vui lòng kiểm tra mã xác minh email của bạn"
                        email_item = email_page.locator("div.flex-grow.cursor-pointer:has-text('Vui lòng kiểm tra mã xác minh email của bạn')").first
                        if email_item.is_visible():
                            email_item.click()
                            time.sleep(2)
                            
                            # Extract verification code from otpCode div
                            otp_element = email_page.locator("div.otpCode")
                            if otp_element.is_visible():
                                verification_code = otp_element.text_content().strip()
                                break
                    except Exception as e:
                        pass
                    
                    if verification_code:
                        break
                        
                except Exception as e:
                    # If reload fails, wait and try again
                    time.sleep(5)
                    
            if not verification_code:
                return False, "Could not find verification code in email"
            
            # 8. Enter verification code on signup page (already open, don't reload)
            time.sleep(1)
            inputs = signup_page.locator("input[type='text']").all()
            if inputs:
                inputs[0].fill(verification_code)
            
            # 9. Click "Xác thực" button
            try:
                verify_button = signup_page.locator("button[type='button']:has-text('Xác thực')")
                verify_button.wait_for(state="visible", timeout=5000)
                time.sleep(1)
                if verify_button.is_visible():
                    verify_button.click()
                    time.sleep(2)
            except Exception as e:
                pass
            
            # 10. Wait for "Đã xác thực thành công" message to appear
            try:
                success_message = signup_page.locator("div._verifiedContainer_1dm1x_29:has-text('Đã xác thực thành công')")
                success_message.wait_for(state="visible", timeout=10000)
                time.sleep(1)
            except Exception as e:
                pass
            
            # 11. Set password
            signup_page.fill("input[type='password']", "@Khoi0909")
            time.sleep(1)
            
            # 12. Agree to terms - click "Đồng ý tất cả"
            signup_page.locator("span:has-text('Đồng ý tất cả')").click()
            time.sleep(1)
            
            # 13. Sign up - click "Đăng ký ngay" button (only after verification success)
            try:
                signup_button_final = signup_page.locator("button[type='submit']:has-text('Đăng ký ngay')")
                if signup_button_final.is_visible():
                    signup_button_final.click()
                    time.sleep(5)
                else:
                    return False, "Final 'Đăng ký ngay' button not visible"
            except Exception as e:
                return False, f"Error clicking final signup button: {str(e)}"
            
            time.sleep(2)
            
            # 14. Click "b+PICK" button on the auto-loaded page
            try:
                bpick_button = signup_page.locator("div._wrapper_173e8_1:has-text('b+PICK')")
                if bpick_button.is_visible():
                    bpick_button.click()
                    time.sleep(3)  # Wait 3s for page to auto-load
            except Exception as e:
                pass
            
            # 15. Click on the voting card
            try:
                voting_card = signup_page.locator("span._title_1q0oh_40").filter(has_text="Vote for the LoL Pro").first
                if voting_card.is_visible():
                    voting_card.click()
                    signup_page.wait_for_load_state("networkidle", timeout=10000)
                    time.sleep(2)
            except Exception as e:
                pass
            
            # 16. Select voting option (click on Hanwha Life Esports Gumayusi)
            try:
                vote_option = signup_page.locator("span.SelectItem_titleSpan__9naiY").filter(has_text="Hanwha Life Esports Gumayusi")
                if vote_option.is_visible():
                    vote_option.click()
                    time.sleep(1)
            except Exception as e:
                pass
            
            # 17. Click "Gửi đi" button to submit vote
            try:
                submit_button = signup_page.locator("button:has-text('Gửi đi')")
                if submit_button.is_visible():
                    submit_button.click()
                    time.sleep(2)
            except Exception as e:
                pass
            
            return True, None
            
        except Exception as e:
            return False, f"Exception: {str(e)}"
        finally:
            email_page.close()
            signup_page.close()
            browser.close()

def run_single_vote_task(task_id, total_votes, successful_votes_list, task_stats, completed_tasks, total_tasks, total_target_votes):
    """Run voting process for a single task"""
    task_successful = 0
    task_failed = 0
    task_start_time = time.time()
    vote_times = []
    
    print(f"[Task {task_id}] 🚀 STARTED - Target: {total_votes} votes ({datetime.now().strftime('%H:%M:%S')})")
    
    for i in range(total_votes):
        vote_start = time.time()
        success, error_msg = create_account_and_vote()
        if success:
            vote_end = time.time()
            vote_duration = vote_end - vote_start
            vote_times.append(vote_duration)
            
            task_successful += 1
            successful_votes_list.append(1)
            
            # Calculate and display overall progress
            total_votes_done = len(successful_votes_list)
            progress_percent = (total_votes_done / total_target_votes * 100)
            print(f"[Task {task_id}] Vote {i+1}/{total_votes} ✅ | Overall: {total_votes_done}/{total_target_votes} ({progress_percent:.1f}%)")
        else:
            task_failed += 1
            print(f"[Task {task_id}] ❌ FAILED at vote {i + 1}/{total_votes} | Total failed: {task_failed} ==> {error_msg or 'Unknown error'}")
        
        # Wait between attempts to avoid rate limiting
        if i < total_votes - 1:
            time.sleep(10)
    
    task_end_time = time.time()
    task_duration = task_end_time - task_start_time
    
    # Save task stats
    task_stats[task_id] = {
        'successful': task_successful,
        'failed': task_failed,
        'duration': task_duration,
        'avg_vote_time': sum(vote_times) / len(vote_times) if vote_times else 0,
        'votes_per_hour': (task_successful / task_duration * 3600) if task_duration > 0 else 0
    }
    
    # Mark task as completed and show progress
    completed_tasks.append(1)
    completed_count = len(completed_tasks)
    progress_percent = (completed_count / total_tasks * 100)
    
    print(f"[Task {task_id}] ✅ COMPLETED - {task_successful}/{total_votes} success | {task_duration/60:.1f}min | {task_stats[task_id]['votes_per_hour']:.0f} votes/hr ({datetime.now().strftime('%H:%M:%S')})")
    print(f"[Progress] {completed_count}/{total_tasks} tasks done ({progress_percent:.0f}% workload completed)")

def run_multiple_votes(num_votes, num_tasks=10):
    """Run the voting process with multiple parallel tasks"""
    print(f"\n{'='*70}")
    print(f"🚀 STARTING PARALLEL VOTING SYSTEM")
    print(f"{'='*70}")
    print(f"Tasks: {num_tasks} parallel threads")
    print(f"Votes per task: {num_votes}")
    print(f"Total target: {num_tasks * num_votes} votes")
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")
    
    successful_votes_list = []
    task_stats = {}
    completed_tasks = []
    threads = []
    overall_start = time.time()
    total_target_votes = num_tasks * num_votes
    
    # Create and start threads
    for task_id in range(1, num_tasks + 1):
        thread = threading.Thread(
            target=run_single_vote_task,
            args=(task_id, num_votes, successful_votes_list, task_stats, completed_tasks, num_tasks, total_target_votes)
        )
        threads.append(thread)
        thread.start()
        time.sleep(2)  # Delay 2s between starting tasks
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    overall_end = time.time()
    overall_duration = overall_end - overall_start
    
    # Calculate overall stats
    total_successful = len(successful_votes_list)
    total_failed = (num_tasks * num_votes) - total_successful
    total_target = num_tasks * num_votes
    success_rate = (total_successful / total_target * 100) if total_target > 0 else 0
    overall_votes_per_hour = (total_successful / overall_duration * 3600) if overall_duration > 0 else 0
    
    # Print detailed summary
    print(f"\n{'='*70}")
    print(f"📊 PERFORMANCE SUMMARY")
    print(f"{'='*70}")
    print(f"\n⏱️  TIMING:")
    print(f"   Total duration: {overall_duration/60:.2f} minutes ({overall_duration/3600:.2f} hours)")
    print(f"   Start: {datetime.fromtimestamp(overall_start).strftime('%H:%M:%S')}")
    print(f"   End: {datetime.fromtimestamp(overall_end).strftime('%H:%M:%S')}")
    
    print(f"\n✅ RESULTS:")
    print(f"   Successful: {total_successful}/{total_target} ({success_rate:.1f}%)")
    print(f"   Failed: {total_failed}")
    print(f"   Success rate: {success_rate:.1f}%")
    
    print(f"\n⚡ SPEED:")
    print(f"   Overall: {overall_votes_per_hour:.1f} votes/hour")
    print(f"   Avg time/vote: {overall_duration/total_successful:.1f}s") if total_successful > 0 else None
    
    if task_stats:
        avg_task_speed = sum(s['votes_per_hour'] for s in task_stats.values()) / len(task_stats)
        print(f"   Avg per task: {avg_task_speed:.1f} votes/hour")
    
    print(f"\n📈 TASK BREAKDOWN:")
    for task_id in sorted(task_stats.keys()):
        stats = task_stats[task_id]
        print(f"   Task {task_id}: {stats['successful']} votes | "
              f"{stats['duration']/60:.1f}min | "
              f"{stats['votes_per_hour']:.1f} votes/hr | "
              f"{stats['avg_vote_time']:.1f}s/vote")
    
    print(f"\n{'='*70}")
    print(f"🎉 ALL TASKS COMPLETED!")
    print(f"{'='*70}\n")

# Run the script
if __name__ == "__main__":
    # Number of votes per task
    VOTES_PER_TASK = 10000
    # Number of parallel tasks (Reduce to 3-5 if getting timeouts)
    NUM_TASKS = 15
    
    run_multiple_votes(VOTES_PER_TASK, NUM_TASKS)
